"""UNDP Design System building blocks for NiceGUI pages.

Each helper emits the markup documented at https://design.undp.org so the official
stylesheets (loaded by :func:`load_design_system`) style it. Keep class names in step
with the design system rather than inventing new ones; app-specific additions live in
static/theme.css under the ``ihub-`` prefix.
"""

from collections.abc import Callable, Sequence
from pathlib import Path
from typing import Any

from nicegui import ui
from nicegui.elements.mixins.text_element import TextElement

# Pinned so a design system release never restyles the app unannounced.
UNDP_DS_VERSION = "2.0.4"
UNDP_DS_CDN = f"https://cdn.jsdelivr.net/npm/@undp/design-system-assets@{UNDP_DS_VERSION}"
UNDP_DS_COMPONENTS = (
    "country-site-header",
    "menu",
    "mobile-nav",
    "breadcrumbs",
    "buttons",
    "cta-link",
    "content-card",
    "chips",
    "loader",
    "footer",
)

UNDP_BLUE = "#006eb5"
UNDP_RED = "#d12800"

STATIC_DIR = Path(__file__).parent / "static"
ASSETS = "/static/undp"


class Tag(TextElement):
    """A plain HTML element with escaped text, e.g. ``Tag('h5', 'Title')``."""

    def __init__(self, tag: str, text: str = "") -> None:
        super().__init__(tag=tag, text=text)


def _asset_url(name: str) -> str:
    """URL of a static file, versioned by its modification time.

    Checked on every render so an edited file gets a new URL even when the
    server has not restarted, and browsers never serve a stale cached copy.
    """
    version = int((STATIC_DIR / name).stat().st_mtime)
    return f"/static/{name}?v={version}"


def _is_external(url: str) -> bool:
    return url.startswith("http")


def is_active(path: str, current: str) -> bool:
    if _is_external(path):
        return False
    return current == path if path == "/" else current.startswith(path)


def load_design_system() -> None:
    """Add the UNDP Design System stylesheets, then the app's own integration layer."""
    ui.colors(primary=UNDP_BLUE, secondary=UNDP_RED, negative=UNDP_RED)
    links = [f'<link rel="stylesheet" href="{UNDP_DS_CDN}/css/base-minimal.min.css">']
    links += [
        f'<link rel="stylesheet" href="{UNDP_DS_CDN}/css/components/{name}.min.css">'
        for name in UNDP_DS_COMPONENTS
    ]
    links.append(f'<link rel="stylesheet" href="{_asset_url("theme.css")}">')
    links.append(f'<script src="{_asset_url("nav.js")}"></script>')
    ui.add_head_html("".join(links))


# ---------------------------------------------------------------------------
# Atoms
# ---------------------------------------------------------------------------

def image(src: str, alt: str) -> ui.element:
    return ui.element("img").props(f'src="{src}" alt="{alt}"')


def link(label: str, url: str, classes: str = "") -> ui.link:
    """An anchor; external URLs open in a new tab."""
    return ui.link(label, url, new_tab=_is_external(url)).classes(classes)


def button(
    label: str,
    on_click: Callable[..., Any] | None = None,
    *,
    variant: str = "primary",
    arrow: bool = False,
    small: bool = False,
    disabled: bool = False,
) -> Tag:
    """Design system CTA button (``primary`` is red, ``secondary`` is blue).

    ``variant="tertiary"`` gives a quiet text button for secondary actions such as
    *Cancel* or *Delete*, which the design system renders as plain bold text.
    """
    if variant == "tertiary":
        classes = "ihub-text-button"
    else:
        classes = f"button button-{variant} button-{'arrow' if arrow else 'without-arrow'}"
    if small:
        classes += " ihub-button--small"
    btn = Tag("button", label).classes(classes).props('type="button"')
    if disabled:
        btn.classes("disabled").props("disabled")
    if on_click is not None:
        btn.on("click", on_click)
    return btn


def cta_link(label: str, url: str | None = None, *, arrow: bool = False) -> ui.element:
    """Bold uppercase link with the red chevron (``arrow=True`` for the animated arrow)."""
    kind = "cta--arrow" if arrow else "cta--space"
    if url is None:
        element = ui.element("span").classes(f"cta__link {kind}")
    else:
        element = ui.link(target=url, new_tab=_is_external(url)).classes(f"cta__link {kind}")
    with element:
        Tag("span", label)
        ui.element("i")
    return element


def breadcrumbs(items: Sequence[tuple[str, str | None]]) -> None:
    """``items`` is ``[(label, url), ...]``; the last item is the current page."""
    with ui.element("nav").classes("breadcrumb").props('aria-label="breadcrumbs"'):
        with ui.element("ul"):
            for index, (label, url) in enumerate(items):
                is_last = index == len(items) - 1
                if is_last or not url:
                    Tag("li", label).props('aria-current="page"' if is_last else "")
                else:
                    with ui.element("li"):
                        ui.link(label, url)


def page_heading(
    title: str,
    crumbs: Sequence[tuple[str, str | None]] | None = None,
    description: str | None = None,
) -> ui.element:
    """Breadcrumbs, page title and optional lead text.

    Returns the actions slot to the right of the title, so callers can add buttons.
    """
    with ui.element("div").classes("ihub-page-heading"):
        if crumbs:
            breadcrumbs(crumbs)
        with ui.element("div").classes("ihub-page-heading__row"):
            with ui.element("div").classes("ihub-page-heading__text"):
                Tag("h2", title)
                if description:
                    Tag("p", description).classes("ihub-lead")
            actions = ui.element("div").classes("ihub-page-heading__actions")
    return actions


def chip(label: str, tone: str = "") -> Tag:
    """Small status label in the design system chip style."""
    return Tag("span", label).classes(f"chip ihub-chip {f'ihub-chip--{tone}' if tone else ''}")


# ---------------------------------------------------------------------------
# Header and footer (Country Site Header + "simple" Footer)
# ---------------------------------------------------------------------------

def site_header(
    *,
    region: str,
    title: str,
    nav_items: Sequence[tuple[str, str]],
    current_path: str,
    actions: Callable[[], None],
    mobile_options: Callable[[], None],
) -> None:
    """The design system Country Site Header with desktop menu and mobile navigation.

    ``actions`` renders the right-hand controls (desktop); ``mobile_options`` renders the
    account links at the bottom of the mobile navigation panel.
    """
    with ui.element("header").classes("country-header"):
        with ui.element("section").classes("header"):
            with ui.element("div").classes("grid-container fluid"):
                with ui.element("div").classes("grid-x grid-margin-x align-content-middle"):
                    with ui.element("div").classes("cell small-8 large-auto shrink align-self-middle top-left"):
                        with ui.link(target="/").classes("logo").props('title="Insights Hub home"'):
                            image(f"{ASSETS}/undp-logo-blue.svg", "UNDP logo")
                        with ui.element("div").classes("site-title"):
                            if region:
                                with ui.element("span"):
                                    ui.link(region, "/")
                            with ui.element("span"):
                                ui.link(title, "/")

                    with ui.element("div").classes("cell small-1 large-auto align-content-middle top-center"):
                        with ui.element("nav").classes("menu").props('aria-label="Main navigation"'):
                            with ui.element("ul"):
                                for label, url in nav_items:
                                    with ui.element("li"):
                                        item = link(label, url)
                                        if is_active(url, current_path):
                                            item.classes("selected").props('aria-current="page"')

                    with ui.element("div").classes("cell small-3 large-auto top-right"):
                        with ui.element("div").classes("ihub-header-actions"):
                            actions()
                        with ui.element("button").classes("menu-hamburger").props(
                            'type="button" aria-label="Open menu" aria-expanded="false" '
                            'aria-controls="ihub-mobile-nav"'
                        ).on("click", js_handler="() => undpToggleNav()"):
                            for position in ("top", "middle", "bottom"):
                                ui.element("span").classes(f"hamburger-line line-{position}")

                    with ui.element("div").classes("mobile-nav").props('id="ihub-mobile-nav"'):
                        with ui.element("div").classes("grid-x"):
                            with ui.element("div").classes("cell mobile-links"):
                                with ui.element("ul"):
                                    for label, url in nav_items:
                                        with ui.element("li"):
                                            item = link(label, url, "cta__link cta--space no-submenu")
                                            if is_active(url, current_path):
                                                item.props('aria-current="page"')
                                with ui.element("div").classes("mobile-nav-options"):
                                    mobile_options()


def site_footer(links: Sequence[tuple[str, str]]) -> None:
    """The design system "simple" footer on the UNDP blue background."""
    with ui.element("footer").classes("footer"):
        with ui.element("div").classes("grid-x"):
            with ui.element("div").classes("cell medium-10 medium-offset-1 footer-inner"):
                with ui.element("div").classes("grid-x footer-top"):
                    with ui.element("div").classes("cell medium-5"):
                        with ui.element("div").classes("footer-logo"):
                            with ui.link(target="https://www.undp.org", new_tab=True):
                                image(f"{ASSETS}/undp-logo-white.svg", "UNDP logo")
                            ui.html("United Nations<br>Development Programme", sanitize=False, tag="h5")
                with ui.element("div").classes("grid-x footer-bottom"):
                    with ui.element("div").classes("cell medium-5"):
                        Tag("p", "© United Nations Development Programme")
                    with ui.element("div").classes("cell medium-6"):
                        with ui.element("ul").classes("footer-lists"):
                            for label, url in links:
                                with ui.element("li"):
                                    link(label, url)


# ---------------------------------------------------------------------------
# Cards
# ---------------------------------------------------------------------------

def card_grid() -> ui.element:
    """Responsive grid for content cards: one column on mobile, two on tablet, three on desktop."""
    return ui.element("div").classes("grid-x grid-margin-x content-card-wrapper ihub-card-grid")


def folder_card(
    *,
    label: str,
    url: str,
    tag: str = "App",
    on_delete: Callable[..., Any] | None = None,
    delete_label: str = "Delete",
) -> None:
    """A fully clickable content card that leads into a folder."""
    with ui.element("div").classes("cell medium-6 large-4"):
        with ui.element("div").classes("content-card card ihub-card"):
            with ui.link(target=url):
                Tag("h6", tag)
                with ui.element("div").classes("content-caption"):
                    Tag("h5", label)
                    cta_link("Explore")
            if on_delete is not None:
                ui.button(icon="close", on_click=on_delete) \
                    .props(f'flat dense round size=sm aria-label="{delete_label}"') \
                    .classes("ihub-card__delete") \
                    .tooltip(delete_label)


def notebook_card(*, label: str, description: str, tag: str = "Notebook") -> ui.element:
    """A content card with a description; returns the actions slot for its buttons."""
    with ui.element("div").classes("cell medium-6 large-4"):
        with ui.element("div").classes("content-card ihub-card ihub-card--actions"):
            Tag("h6", tag)
            with ui.element("div").classes("content-caption"):
                Tag("h5", label)
                Tag("p", description).classes("ihub-card__description")
            actions = ui.element("div").classes("ihub-card__actions")
    return actions


def empty_state(message_html: str, *, icon: str = "folder_off") -> ui.element:
    """A centred message panel; returns a slot for an optional call to action."""
    with ui.element("div").classes("ihub-empty-state"):
        ui.icon(icon).classes("ihub-empty-state__icon")
        ui.html(message_html, sanitize=False, tag="p")
        slot = ui.element("div").classes("ihub-empty-state__actions")
    return slot


def dialog_card(title: str, *, danger: bool = False) -> ui.card:
    """The inner card of a confirmation/form dialog, styled like the design system modal."""
    card = ui.card().classes("ihub-dialog").props("flat square")
    with card:
        Tag("h4", title).classes("ihub-dialog__title" + (" ihub-dialog__title--danger" if danger else ""))
    return card
