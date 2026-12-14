import asyncio


from insightshub import gitui
from nicegui import ui
from fastapi import Request, Response
from insightshub.auth import User, authenticate, page_url, sign_in_url, sign_out_url
from insightshub.config import settings
from insightshub.utils import get_md_pages
from insightshub.server import nicegui_app  # noqa: F401  (keeps the server/pages import order)
from insightshub import components as ds
from contextlib import asynccontextmanager
import logging
from urllib.parse import quote


logger = logging.getLogger(__name__)


REPO_URL = "https://github.com/UNDP-Data/geo-insights-hub"

NAV_ITEMS = [
    ("Home", "/"),
    ("Notebooks", "/notebooks"),
    ("Settings", "/settings"),

]


RESERVED_SLUGS = set([e[0].lower() for e in NAV_ITEMS])


def _build_nav_items() -> list[tuple[str, str]]:

    extra_md = [
        (slug.replace("-", " ").replace("_", " ").title(), f"/{slug}")
        for slug in get_md_pages()
        if slug.lower() not in RESERVED_SLUGS
    ]
    # Order: Home, Apps, <custom repo .md pages>, Settings
    return [NAV_ITEMS[0], *extra_md, *NAV_ITEMS[1:]]


FOOTER_LINKS = [
    ("About UNDP", "https://www.undp.org/about-us"),
    ("Terms of use", "https://www.undp.org/copyright-terms-use"),
    ("Source code", REPO_URL),
]


def _header_icon(icon: str, tooltip: str, on_click, *, active: bool = False) -> ui.button:
    """A square icon button in the header, in UNDP blue like the design system's header icons."""
    return ui.button(icon=icon, on_click=on_click) \
        .props(f'flat dense size="lg" color="primary" aria-label="{tooltip}"') \
        .classes("ihub-header-icon" + (" ihub-header-icon--active" if active else "")) \
        .tooltip(tooltip)


def _account(request: Request, user: User | None) -> None:
    is_authenticated = user.is_authenticated
    rd = page_url(request)

    # Dynamically determine the action based on auth status
    action = "sign_out" if is_authenticated else "start"
    current = request.url.path

    # --- 1. MANAGEMENT ICONS (Placed first so they appear on the left) ---
    _header_icon("dns", "Session Manager", lambda: ui.navigate.to("/sessions"),
                 active=ds.is_active("/sessions", current))

    if is_authenticated:
        _header_icon("tune", "System Settings", lambda: ui.navigate.to("/settings"),
                     active=ds.is_active("/settings", current))
        ui.element("div").classes("ihub-header-divider")

    # --- 2. THE IDENTITY BUTTON (Placed last so it appears on the right) ---
    async def go_auth():
        verb = "sign in" if action == "start" else "sign out"
        logger.debug(f"Going to {verb} via /_auth/bounce")
        identity_btn.props("loading")
        await asyncio.sleep(.1)
        safe_rd = quote(rd, safe="")
        ui.navigate.to(f"/_auth/bounce?action={action}&rd={safe_rd}")

    identity_btn = _header_icon(
        "account_circle",
        f"Connected as {user.email}. Click to sign out" if is_authenticated else "Sign in",
        go_auth,
        active=is_authenticated,
    )


def _mobile_options(request: Request, user: User) -> None:
    if user.is_authenticated:
        ds.Tag("span", f"Signed in as {user.display_name}").classes("ihub-mobile-user")
        ui.link("Session manager", "/sessions")
        ui.link("Sign out", sign_out_url(request))
    else:
        ui.link("Session manager", "/sessions")
        ui.link("Sign in", sign_in_url(request))


def _header(request: Request, user: User) -> None:
    ds.site_header(
        region=settings.header_label,
        title=settings.app_name,
        nav_items=_build_nav_items(),
        current_path=request.url.path,
        actions=lambda: _account(request, user),
        mobile_options=lambda: _mobile_options(request, user),
    )


@asynccontextmanager
async def standard_page(title: str = None, request: Request = None, response: Response = None):
    """A reusable layout with a header, main content area, and footer."""

    # 1. Always try extracting/authenticating fresh from the current request first
    user = await authenticate( url=settings.private_auth_url,request=request, response=response,forward_headers=False)
    logger.debug(f'User: {user.email} in {title}')


    # Trigger Git sync using the user
    await asyncio.to_thread(gitui.sync_repo_task, user)


    ds.load_design_system()
    _header(request=request, user=user)
    with ui.element("main").classes("grid-container ihub-main"):
        yield user
    ds.site_footer(FOOTER_LINKS)
