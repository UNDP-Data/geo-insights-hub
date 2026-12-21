
"""Site pages. Importing this module registers the routes with NiceGUI."""
from fastapi import Request, Response
import os
from pathlib import Path
from insightshub.layout import standard_page
from insightshub.auth import  page_url
from insightshub import marutil as mu
from insightshub.kubespawner import handle_session_launch
from insightshub.kube_session_manager import manager
import asyncio
from fastapi.responses import RedirectResponse
from urllib.parse import quote
from nicegui import ui
from insightshub.config import settings
from insightshub.utils import get_md_pages
from insightshub import gitui
from insightshub.utils import is_marimo_notebook
from insightshub import components as ds
from html import escape
import logging




logger = logging.getLogger(__name__)


DEFAULT_HOME_MD = """
# Welcome to Insights Hub

<p class="ihub-lead">
  <strong>Insights Hub</strong> is UNDP’s interactive platform for turning data into sustainable development insights—spanning poverty, economic recovery, climate modeling, and geospatial analysis. Launch ready-to-use data apps and reactive Python notebooks directly in your browser on on-demand cloud compute, with no local setup required.
</p>
"""


def _find_md_page(slug: str) -> Path | None:
    """Case-insensitive lookup in get_md_pages()."""
    target = slug.lower()
    for key, path in get_md_pages().items():
        if key.lower() == target:
            return path
    return None


@ui.page("/")
async def home(request: Request, response: Response) -> None:
    async with standard_page(title="Insights Hub", request=request, response=response) as user:
        home_md = _find_md_page("home")
        content = home_md.read_text(encoding="utf-8") if home_md else DEFAULT_HOME_MD
        ui.markdown(content, extras=["fenced-code-blocks", "tables"])


@ui.page("/notebooks")
@ui.page('/notebooks/{subpath:path}')
async def notebooks(request: Request, response:Response,  subpath: str = "") -> None:

    async with standard_page(title="Notebooks", request=request, response=response) as user:


        # 1. Traversal protection
        try:
            current_dir = (gitui.NOTEBOOKS_DIR / subpath).resolve()
            current_dir.relative_to(gitui.NOTEBOOKS_DIR.resolve())
        except (ValueError, RuntimeError):
            ui.notify("Invalid path trajectory.", type="negative")
            ui.navigate.to("/")
            return
        logger.debug(f"Current dir {current_dir}")
        can_edit = bool(user and user.is_authenticated)

        # 2. Helper for missing directory / unauthenticated empty state
        def render_auth_prompt(msg: str):
            actions = ds.empty_state(msg)
            if not can_edit:
                with actions:
                    async def go_auth():
                        ui.navigate.to(
                            f"/_auth/bounce?action=start&rd={quote(page_url(request), safe='')}"
                        )

                    ds.button("Sign in", go_auth, variant="primary", arrow=True)

        # 3. Handle directory conditions
        msg = (
            "The notebooks directory is currently empty on this server. You must be authenticated "
            f"to check out the <strong>{escape(settings.nb_github_repo)}</strong> workspace."
        )

        if not current_dir.exists():
            # ui.notify(f"Current dir {current_dir}", type="negative")
            render_auth_prompt(msg)
            if can_edit:
                if await asyncio.to_thread(gitui.sync_repo_task, user=user) and current_dir.exists():
                    ui.navigate.reload()
            return



        if not can_edit:
            if gitui.repo_is_public(settings.nb_github_repo):
                await asyncio.to_thread(gitui.sync_repo_task) # do not return,m co and contineu

            else:
                render_auth_prompt(msg)
                return

        # --- PAGE HEADING: breadcrumbs, title and actions ---
        crumbs = None
        if subpath:
            parts = Path(subpath).parts
            crumbs = [("Notebooks", "/notebooks")]
            for depth, part in enumerate(parts):
                crumbs.append((part.replace("_", " "), "/notebooks/" + "/".join(parts[: depth + 1])))
        title_label = current_dir.name.replace('_', ' ').capitalize() if subpath else "Notebooks"

        actions = ds.page_heading(title_label, crumbs)
        if can_edit:
            with actions:
                async def handle_manual_sync():
                    ui.notify("Pulling latest changes from GitHub...", type="info")
                    await asyncio.to_thread(gitui.sync_repo_task, user)
                    ui.notify("Sync complete!", type="positive")
                    ui.navigate.reload()

                ds.button(
                    "New notebook",
                    lambda e: gitui.open_create_notebook_dialog(current_subpath=subpath, user=user),
                    variant="primary",
                    small=True,
                )
                ds.button("Sync", handle_manual_sync, variant="secondary", small=True) \
                    .tooltip("Pull the latest changes from GitHub")

        # --- THE GRID ---
        items = [
            item for item in current_dir.iterdir()
            if not item.name.startswith('.') and item.name != "__init__.py"
        ]
        items.sort(key=lambda x: (not x.is_dir(), x.name))

        with ds.card_grid():
            for item in items:
                rel_path = item.relative_to(gitui.NOTEBOOKS_DIR)
                name, _ = os.path.splitext(item.name)
                item_label = name.replace('_', ' ')

                # FOLDER / APP CARD
                if item.is_dir():
                    if '__' in item.name or item.name.startswith('_'):
                        continue

                    ds.folder_card(
                        label=item_label,
                        url=f"/notebooks/{rel_path}",
                        on_delete=(
                            (lambda e, p=rel_path, n=item.name: gitui.confirm_delete_folder(
                                folder_path=p, folder_name=n, user=user))
                            if can_edit else None
                        ),
                        delete_label=f"Delete folder {item_label}",
                    )

                # NOTEBOOK CARD
                elif item.suffix == '.py':
                    if not is_marimo_notebook(item.absolute()):
                        continue

                    descr = mu.get_global_metadata(str(item.absolute()))
                    card_actions = ds.notebook_card(
                        label=item_label,
                        description=descr or "Interactive analytics and dashboard module.",
                    )
                    with card_actions:
                        ds.button(
                            "Launch",
                            lambda e, p=str(rel_path): handle_session_launch(
                                notebook_path=p, mode="run", user=user, parent_url=request.url),
                            variant="primary",
                            arrow=True,
                            small=True,
                        ).tooltip("View as interactive app")

                        if can_edit:
                            ds.button(
                                "Edit",
                                lambda e, p=str(rel_path): handle_session_launch(
                                    notebook_path=p, mode="edit", user=user, parent_url=request.url),
                                variant="secondary",
                                small=True,
                            ).tooltip("Edit notebook")
                            ds.button(
                                "Delete",
                                lambda e, p=str(rel_path), n=item_label: gitui.confirm_delete_notebook(
                                    notebook_path=p, notebook_name=n, user=user),
                                variant="tertiary",
                                small=True,
                            ).tooltip("Delete notebook")


@ui.page("/settings")
async def app_settings(request: Request, response: Response) -> None:
    async with standard_page(title="Settings", request=request, response=response) as user:
        ds.page_heading("Settings", description="Your account as seen by Insights Hub.")
        with ui.element("dl").classes("ihub-details"):
            ds.Tag("dt", "Email")
            ds.Tag("dd", user.email or "Not signed in")
            ds.Tag("dt", "Groups")
            ds.Tag("dd", ", ".join(user.groups) if user.groups else "None")



@ui.page("/sessions")
async def session_manager(request: Request, response: Response) -> None:

    async with standard_page(title="Session manager", request=request, response=response) as user:
        is_adm = 'adm' in [e.split(':')[1] for e in user.groups if ':' in e]

        scope = "all users (admin)" if is_adm else user.email
        actions = ds.page_heading(
            "Session manager",
            description=f"Active Marimo sessions for {scope}.",
        )

        # Session list container
        list_container = ui.element("div").classes("ihub-rows")

        async def kill_session(session_id: str):
            await manager.delete_session(session_id)
            ui.notify(f"Terminating cluster session {session_id}...", type='info')
            await asyncio.sleep(0.5)
            refresh_list()

        async def kill_all_sessions():
            user_sessions = manager.get_user_sessions(user.email if not is_adm else None)
            for s in user_sessions:
                await manager.delete_session(s.session_id)
            ui.notify("Terminated all user workloads.", type='warning')
            await asyncio.sleep(0.5)
            refresh_list()

        with actions:
            ds.button("Refresh", lambda: refresh_list(), variant="secondary", small=True) \
                .tooltip("Refresh status")
            ds.button("Delete all", kill_all_sessions, variant="tertiary", small=True) \
                .tooltip("Delete all sessions")

        def refresh_list():
            list_container.clear()
            if not is_adm:
                user_sessions = manager.get_user_sessions(user.email)
            else:
                user_sessions = manager.get_user_sessions()

            if not user_sessions:
                with list_container:
                    ds.empty_state("No active notebook sessions found for this user.", icon="dns")
                return

            with list_container:
                for s in user_sessions:
                    if s.status == "Running":
                        tone = "positive"
                    elif s.status == "Pending":
                        tone = "warning"
                    else:
                        tone = "negative"

                    with ui.element("div").classes(f"ihub-row ihub-row--{tone}"):
                        # Left: notebook, status and details
                        with ui.element("div").classes("ihub-row__body"):
                            # Zero-width space after "/" lets long paths wrap at folder boundaries.
                            ds.Tag("h5", s.notebook_path.replace("/", "/\u200b"))
                            with ui.element("div").classes("ihub-row__meta"):
                                ds.chip(s.status, tone)
                                ds.chip(f"{s.session_type.capitalize()} mode")
                                ds.Tag("span", f"ID {s.session_id}").classes("ihub-mono")
                                if s.created_at:
                                    ds.Tag("span", f'Created {s.created_at.strftime("%Y-%m-%d %H:%M:%S")}')
                                ds.Tag("span", f"Owner {s.owner}")

                        # Right: actions
                        with ui.element("div").classes("ihub-row__actions"):
                            join_btn = ds.button(
                                "Open",
                                lambda e, url=s.url: ui.navigate.to(url, new_tab=True),
                                variant="secondary",
                                small=True,
                                disabled=s.status != "Running",
                            )
                            if s.status != "Running":
                                join_btn.tooltip('Session is provisioning...')

                            ds.button(
                                "Delete",
                                lambda e, sid=s.session_id: kill_session(sid),
                                variant="tertiary",
                                small=True,
                            ).tooltip('Delete Kubernetes session')

        # Initial render
        refresh_list()




@ui.page('/_auth/bounce')
async def auth_bounce(action: str, rd: str, request: Request, response:Response, ):
    """Silently clears the cookie and redirects in a single network hop."""

    async with standard_page(title="bounce", request=request, response=response) as user:
        # 2. Construct the auth proxy URL
        target_host = settings.public_auth_url
        final_url = f"{target_host}/{action}?rd={quote(rd, safe=':/%?=&')}"
        #logger.debug(final_url)

        # 3. Instantly redirect the browser (No UI is rendered)
        return RedirectResponse(final_url)

#@ui.page('/datasets')

# async def datasets(request:Request, response:Response)->None:
#
#     async with standard_page(title="Datasets", request=request, response=response) as user:
#         ui.label(f'Most useful datasets for {user.email}')
#

@ui.page("/{slug}")
async def md_page(slug: str, request: Request, response: Response) -> None:

    path = _find_md_page(slug)
    if path is None:
        return Response(status_code=404)

    async with standard_page(title=slug.replace("-", " ").title(), request=request, response=response) as user:
        content = path.read_text(encoding="utf-8")
        ui.markdown(content, extras=["fenced-code-blocks", "tables"])