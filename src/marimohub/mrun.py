#!/usr/bin/env python3
import asyncio
import json
import logging
import os
import sys
import subprocess
import importlib
from starlette.requests import Request
from starlette.responses import JSONResponse
from starlette.routing import Route
from marimohub import mgit

logger = logging.getLogger(__name__)

PIXI_MANIFEST = "/app/pixi.toml"
PIXI_PLATFORM = "linux-64"

# --- Starlette Endpoint Handlers ---

async def handle_session_info(request: Request) -> JSONResponse:
    """Returns runtime identity and branch metadata to hub_toolbar.js."""
    return JSONResponse({
        "username": os.environ.get("GIT_USER_NAME") or os.environ.get("GIT_AUTHOR_NAME") or "Unknown",
        "email": os.environ.get("GIT_USER_EMAIL") or os.environ.get("GIT_AUTHOR_EMAIL") or "",
        "session_id": os.environ.get("SESSION_ID", ""),
        "branch": os.environ.get("BRANCH_NAME", "main"),
        "notebook": os.environ.get("NOTEBOOK_REL_PATH") or os.environ.get("NB_REL_PATH") or "",
        "parent_hub_url": os.environ.get("PARENT_HUB_URL", "/"),
    })


async def handle_commit(request: Request) -> JSONResponse:
    """Stages notebook modifications and commits as the authenticated user."""
    try:
        body = {}
        raw = await request.body()
        if raw:
            body = json.loads(raw)

        message = body.get("message", "")
        # Offload blocking Git I/O to a worker thread
        result = await asyncio.to_thread(mgit.commit_and_push, message)
        return JSONResponse(result)
    except Exception as e:
        logger.exception("Commit failed")
        return JSONResponse({"status": "error", "detail": str(e)}, status_code=400)


async def handle_publish(request: Request) -> JSONResponse:
    """Pushes branch, creates a GitHub Pull Request, and auto-merges or reports conflicts."""
    try:
        body = {}
        raw = await request.body()
        if raw:
            body = json.loads(raw)

        title = body.get("title")
        # Offload blocking Git & GitHub API calls to a worker thread
        result = await asyncio.to_thread(mgit.publish_to_pr, title)
        return JSONResponse(result)
    except Exception as e:
        logger.exception("Publish failed")
        return JSONResponse({"status": "error", "detail": str(e)}, status_code=400)

async def handle_merge(request: Request) -> JSONResponse:
    """Merges the active branch's Pull Request via GitHub API."""
    try:
        # Offload blocking API call to a worker thread
        result = await asyncio.to_thread(mgit.merge_pr)
        return JSONResponse(result)
    except Exception as e:
        logger.exception("Merge failed")
        return JSONResponse({"status": "error", "detail": str(e)}, status_code=400)

async def _delayed_kill():
    """Waits briefly for HTTP response to reach the browser before requesting pod teardown."""
    await asyncio.sleep(0.5)
    try:
        await asyncio.to_thread(mgit.terminate_session)
    except Exception as e:
        logger.error(f"Background session termination failed: {e}")


async def handle_kill(request: Request) -> JSONResponse:
    """Schedules cluster callback to delete the Kubernetes Job after responding to the client."""
    asyncio.create_task(_delayed_kill())
    return JSONResponse({"status": "terminating"})


def register_hub_routes(app):
    """
    Mounts /hub/* endpoints ahead of Marimo routes.
    Must be inserted at index 0 so Marimo's catch-all SPA static asset
    routes do not intercept them.
    """
    hub_routes = [
        Route("/hub/session-info", handle_session_info, methods=["GET"]),
        Route("/hub/commit", handle_commit, methods=["POST"]),
        Route("/hub/publish", handle_publish, methods=["POST"]),
        Route("/hub/merge", handle_merge, methods=["POST"]),
        Route("/hub/kill", handle_kill, methods=["POST"]),
    ]

    for route in reversed(hub_routes):
        app.routes.insert(0, route)

    logger.info("Successfully mounted Insights Hub routes: /hub/*")


# --- Monkey-Patching Marimo's Starlette Builder ---

def apply_marimo_patches():
    """Patches create_starlette_app across Marimo server modules."""
    patched = False

    target_modules = (
        "marimo._server.server",
        "marimo._server.main",
        "marimo._server.sessions",
    )

    for module_name in target_modules:
        try:
            mod = __import__(module_name, fromlist=["create_starlette_app"])
            if hasattr(mod, "create_starlette_app"):
                orig_create = getattr(mod, "create_starlette_app")

                def make_patched_create(orig_fn):
                    def _patched(*args, **kwargs):
                        app = orig_fn(*args, **kwargs)
                        register_hub_routes(app)
                        return app
                    return _patched

                setattr(mod, "create_starlette_app", make_patched_create(orig_create))
                patched = True
                logger.info(f"Patched create_starlette_app in {module_name}")
        except (ImportError, AttributeError) as err:
            logger.debug(f"Skipping patch on {module_name}: {err}")

    if not patched:
        logger.warning("Could not find create_starlette_app to patch in standard Marimo modules.")





def _parse_pkg_env(var_name: str) -> list[str]:
    raw = os.environ.get(var_name, "").strip()
    return [p.strip() for p in raw.split(",") if p.strip()]


def _run_pixi_add(packages: list[str], pypi: bool = False) -> tuple[bool, list[str]]:
    """
    Installs packages in one Pixi solve. On batch failure, retries individually.
    Returns (installed_any, failed_packages).
    """
    if not packages:
        return False, []

    base_cmd = [
        "pixi", "add",
        "--manifest-path", PIXI_MANIFEST,
        "--platform", PIXI_PLATFORM,
    ]
    if pypi:
        base_cmd.append("--pypi")

    source = "PyPI" if pypi else "conda-forge"
    logger.info(f"Installing {source} packages via Pixi: {packages}")

    try:
        subprocess.run(
            [*base_cmd, *packages],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        logger.info(f"Successfully installed {source} batch: {packages}")
        return True, []
    except subprocess.CalledProcessError as e:
        logger.warning(
            f"Batch {source} install failed ({e.stderr.strip()}); retrying individually..."
        )

    installed_any = False
    failed: list[str] = []
    for pkg in packages:
        try:
            subprocess.run(
                [*base_cmd, pkg],
                check=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
            )
            logger.info(f"Successfully installed {source} package: {pkg}")
            installed_any = True
        except subprocess.CalledProcessError as e:
            logger.error(f"Failed to install {source} package '{pkg}': {e.stderr.strip()}")
            failed.append(pkg)

    return installed_any, failed


def refresh_pixi_env() -> None:
    """Applies Pixi activation variables (e.g., GDAL_DATA, PROJ_DATA) to the live process."""
    try:
        res = subprocess.run(
            ["pixi", "shell-hook", "--manifest-path", PIXI_MANIFEST, "--as-is", "--json"],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        env_vars = json.loads(res.stdout).get("environment_variables", {})
        for key, value in env_vars.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = str(value)
        logger.info("Refreshed Pixi activation environment variables.")
    except (subprocess.CalledProcessError, json.JSONDecodeError) as e:
        logger.error(f"Failed to refresh Pixi shell-hook environment: {e}")


def install_notebook_deps(conda_packages: list[str], pypi_packages: list[str]) -> None:
    """Installs Conda packages first, falls back failed Conda packages to PyPI, then refreshes env."""
    if not conda_packages and not pypi_packages:
        logger.info("No external packages to install.")
        return

    installed_conda, failed_conda = _run_pixi_add(conda_packages, pypi=False)

    if failed_conda:
        logger.info(f"Falling back failed conda-forge packages to PyPI: {failed_conda}")

    combined_pypi = list(dict.fromkeys([*pypi_packages, *failed_conda]))
    installed_pypi, failed_pypi = _run_pixi_add(combined_pypi, pypi=True)

    if failed_pypi:
        logger.error(f"Unresolvable packages after conda-forge and PyPI attempts: {failed_pypi}")

    if installed_conda:
        refresh_pixi_env()
    if installed_conda or installed_pypi:
        importlib.invalidate_caches()


# --- Execution Entrypoint ---

if __name__ == "__main__":
    name = os.path.basename(os.path.abspath(__file__))
    logger = logging.getLogger(name)

    if len(sys.argv) > 1:
        command = sys.argv[1]

        # 1. Universal dependency installation (Runs for BOTH edit and run)
        conda_pkgs = _parse_pkg_env("MISSING_CONDA_PACKAGES")
        pypi_pkgs = _parse_pkg_env("MISSING_PYPI_PACKAGES")
        if conda_pkgs or pypi_pkgs:
            install_notebook_deps(conda_pkgs, pypi_pkgs)

        # 2. Command branching
        if command == "edit":
            apply_marimo_patches()
            from marimo._cli.cli import main

            main()

        elif command == "run":
            from marimo._cli.cli import main

            main()

        else:
            logger.error("Error: accept only run or edit.")
            sys.exit(1)

    else:
        logger.error("Error: accepts only run or edit.")
        sys.exit(1)