from nicegui import ui
from typing import Callable, Any, Literal
from insightshub.ui.tokens import _TextNode



# ---------------------------------------------------------------------------
# Navigation Helper: UNDP Tabs
# ---------------------------------------------------------------------------
class UndpTabs:
    """UNDP-styled Tabs backed by NiceGUI's reactive ui.tabs + ui.tab_panels."""

    def __init__(self, *, on_change: Callable | None = None) -> None:
        self._tabs = ui.tabs(on_change=on_change).classes("undp-tabs w-full")
        self._panels = ui.tab_panels(self._tabs, animated=False).classes("undp-tab-panels w-full")
        self._first_tab: ui.tab | None = None

    def add_tab(self, label: str, *, active: bool = False) -> ui.tab_panel:
        with self._tabs:
            tab = ui.tab(label)
        if self._first_tab is None or active:
            self._first_tab = tab
            self._tabs.set_value(tab)
            self._panels.set_value(tab)
        with self._panels:
            return ui.tab_panel(tab)



# ---------------------------------------------------------------------------
# 6. Step 4: Navigation & Page Chrome
# ---------------------------------------------------------------------------
UNDP_LOGO_BLUE = "https://cdn.jsdelivr.net/npm/@undp/design-system-assets@2.0.4/images/undp-logo-blue.svg"
UNDP_LOGO_WHITE = "https://cdn.jsdelivr.net/npm/@undp/design-system-assets@2.0.4/images/undp-logo-white.svg"


class LanguageSwitcher(ui.element):
    """UNDP Globe + Language dropdown selector with reactive .value."""

    def __init__(
        self,
        languages: dict[str, str] | None = None,
        *,
        value: str = "en",
        on_change: Callable[[str], Any] | None = None,
    ) -> None:
        super().__init__(tag="div")
        self._languages = languages or {
            "en": "English",
            "fr": "Français",
            "es": "Español",
            "ar": "العربية",
        }
        self._value = value if value in self._languages else next(iter(self._languages))
        self._on_change = on_change

        self.classes("undp-lang-switcher")
        with self:
            ui.icon("language", size="18px")
            self._label = _TextNode("span", self._languages[self._value])
            ui.icon("expand_more", size="18px")
            with ui.menu().props('anchor="bottom right" self="top right"'):
                for code, name in self._languages.items():
                    ui.menu_item(name, on_click=lambda c=code: self.set_value(c))

    @property
    def value(self) -> str:
        return self._value

    def set_value(self, code: str) -> None:
        if code in self._languages:
            self._value = code
            self._label.text = self._languages[code]
            if self._on_change:
                self._on_change(code)


class CountrySiteHeader(ui.element):
    """UNDP Country / Platform Site Header with hanging blue emblem, two-line
    title, locked left navigation cluster (immune to right-side action resizing),
    and responsive mobile drawer."""

    def __init__(
        self,
        *,
        title: str,
        region: str = "United Nations Development Programme",
        nav_items: list[tuple[str, str]],
        current_path: str = "/",
        logo_src: str = UNDP_LOGO_BLUE,
        home_href: str = "/",
        sticky: bool = False,
        on_navigate: Callable[[str], Any] | None = None,
    ) -> None:
        super().__init__(tag="header")
        self.classes("undp-site-header undp-site-header--sticky" if sticky else "undp-site-header")
        self._nav_items = nav_items
        self._current_path = current_path
        self._on_navigate = on_navigate
        self._mobile_open = False

        with self:
            with ui.element("div").classes("undp-site-header__inner"):
                # 1. Left Group: Brand + Menu locked together so right-side actions never shift nav
                with ui.element("div").classes("undp-site-header__left"):
                    logo_link = ui.element("a").classes("undp-site-header__logo").props(f'href="{home_href}"')
                    logo_link.on("click.prevent", lambda: self._go(home_href))
                    with logo_link:
                        ui.element("img").props(f'src="{logo_src}" alt="UNDP Logo"')

                    brand_link = ui.element("a").classes("undp-site-header__brand").props(f'href="{home_href}"')
                    brand_link.on("click.prevent", lambda: self._go(home_href))
                    with brand_link:
                        if region:
                            _TextNode("span", region).classes("undp-site-header__region")
                        _TextNode("span", title).classes("undp-site-header__name")

                    self._nav_el = ui.element("nav").classes("undp-site-header__nav gt-sm")
                    self._render_nav_links()

                # 2. Right Group: Custom actions slot + mobile menu button
                with ui.element("div").classes("undp-site-header__actions"):
                    self.actions = ui.row().classes("items-center gap-2")
                    self._menu_btn = (
                        ui.button(icon="menu", on_click=self._toggle_mobile)
                        .props("flat round dense")
                        .classes("lt-md text-black")
                    )

            # 3. Collapsible Mobile Drawer
            self._mobile_drawer = ui.element("div").classes("undp-mobile-drawer lt-md")
            self._mobile_drawer.set_visibility(False)
            with self._mobile_drawer:
                for label, path in self._nav_items:
                    item = _TextNode("a", label).classes("undp-nav-link").props(f'href="{path}"')
                    item.on("click.prevent", lambda p=path: self._go(p))

    def _is_active(self, path: str) -> bool:
        if path.startswith("http"):
            return False
        return self._current_path == path if path == "/" else self._current_path.startswith(path)

    def _render_nav_links(self) -> None:
        self._nav_el.clear()
        with self._nav_el:
            for label, path in self._nav_items:
                cls = "undp-nav-link undp-nav-link--active" if self._is_active(path) else "undp-nav-link"
                link = _TextNode("a", label).classes(cls).props(f'href="{path}"')
                link.on("click.prevent", lambda p=path: self._go(p))

    def set_active_path(self, path: str) -> None:
        self._current_path = path
        self._render_nav_links()

    def _go(self, path: str) -> None:
        self.set_active_path(path)
        self._mobile_open = False
        self._mobile_drawer.set_visibility(False)
        if self._on_navigate:
            self._on_navigate(path)

    def _toggle_mobile(self) -> None:
        self._mobile_open = not self._mobile_open
        self._mobile_drawer.set_visibility(self._mobile_open)


class GlobalHeader(ui.element):
    """UNDP Global Header with centered emblem, left global links, and right utility slot."""

    def __init__(
        self,
        *,
        nav_items: list[tuple[str, str]],
        logo_src: str = UNDP_LOGO_BLUE,
        on_navigate: Callable[[str], Any] | None = None,
    ) -> None:
        super().__init__(tag="header")
        self.classes("undp-global-header")
        with self:
            with ui.element("div").classes("undp-global-header__inner"):
                with ui.row().classes("items-center gap-6 gt-sm"):
                    for label, path in nav_items:
                        link = _TextNode("a", label).classes("undp-nav-link").props(f'href="{path}"')
                        if on_navigate:
                            link.on("click.prevent", lambda p=path: on_navigate(p))

                with ui.element("div").style("justify-self: center; line-height: 0;"):
                    ui.element("img").props(f'src="{logo_src}" alt="UNDP"').style("width: 40px; height: 82px;")

                self.actions = ui.row().classes("items-center gap-2 justify-end")


class Breadcrumbs(ui.element):
    """UNDP hierarchical breadcrumb trail."""

    def __init__(
        self,
        items: list[tuple[str, str | None]],
        *,
        on_navigate: Callable[[str], Any] | None = None,
    ) -> None:
        super().__init__(tag="nav")
        self.classes("undp-breadcrumbs").props('aria-label="Breadcrumb"')
        with self:
            for idx, (label, href) in enumerate(items):
                is_last = idx == len(items) - 1
                if is_last or not href:
                    _TextNode("span", label).classes("undp-breadcrumbs__current").props('aria-current="page"')
                else:
                    link = _TextNode("a", label).classes("undp-breadcrumbs__link").props(f'href="{href}"')
                    if on_navigate:
                        link.on("click.prevent", lambda h=href: on_navigate(h))
                    _TextNode("span", "/").classes("undp-breadcrumbs__sep")


class Pagination(ui.element):
    """UNDP numbered pagination bar with reactive .page and on_change callback."""

    def __init__(
        self,
        total_pages: int,
        *,
        page: int = 1,
        on_change: Callable[[int], Any] | None = None,
    ) -> None:
        super().__init__(tag="nav")
        self.classes("undp-pagination").props('aria-label="Pagination"')
        self._total_pages = max(1, total_pages)
        self._page = max(1, min(self._total_pages, page))
        self._on_change = on_change
        self._render()

    @property
    def page(self) -> int:
        return self._page

    def set_page(self, page: int) -> None:
        target = max(1, min(self._total_pages, page))
        if target != self._page:
            self._page = target
            self._render()
            if self._on_change:
                self._on_change(self._page)

    def _visible_pages(self) -> list[int | None]:
        if self._total_pages <= 7:
            return list(range(1, self._total_pages + 1))
        pages: list[int | None] = [1]
        if self._page > 3:
            pages.append(None)
        for p in range(max(2, self._page - 1), min(self._total_pages, self._page + 2)):
            pages.append(p)
        if self._page < self._total_pages - 2:
            pages.append(None)
        pages.append(self._total_pages)
        return pages

    def _render(self) -> None:
        self.clear()
        with self:
            prev_btn = _TextNode("button", "‹").classes("undp-page-btn").props('type="button" aria-label="Previous"')
            if self._page <= 1:
                prev_btn.props("disabled")
            else:
                prev_btn.on("click", lambda: self.set_page(self._page - 1))

            for item in self._visible_pages():
                if item is None:
                    _TextNode("span", "…").classes("px-2 text-[#55606e] font-bold")
                else:
                    cls = "undp-page-btn undp-page-btn--active" if item == self._page else "undp-page-btn"
                    btn = _TextNode("button", str(item)).classes(cls).props('type="button"')
                    btn.on("click", lambda p=item: self.set_page(p))

            next_btn = _TextNode("button", "›").classes("undp-page-btn").props('type="button" aria-label="Next"')
            if self._page >= self._total_pages:
                next_btn.props("disabled")
            else:
                next_btn.on("click", lambda: self.set_page(self._page + 1))


class Sidebar(ui.element):
    """UNDP multi-section vertical navigation sidebar."""

    def __init__(
        self,
        sections: dict[str, list[tuple[str, str]]],
        *,
        active_key: str | None = None,
        on_select: Callable[[str], Any] | None = None,
    ) -> None:
        super().__init__(tag="aside")
        self.classes("undp-sidebar")
        self._sections = sections
        self._active_key = active_key
        self._on_select = on_select
        self._render()

    def set_active(self, key: str) -> None:
        self._active_key = key
        self._render()
        if self._on_select:
            self._on_select(key)

    def _render(self) -> None:
        self.clear()
        with self:
            for section_title, items in self._sections.items():
                with ui.element("div"):
                    _TextNode("div", section_title).classes("undp-sidebar__section-title")
                    for label, key in items:
                        is_active = key == self._active_key
                        cls = "undp-sidebar__item undp-sidebar__item--active" if is_active else "undp-sidebar__item"
                        row = ui.element("div").classes(cls)
                        row.on("click", lambda k=key: self.set_active(k))
                        with row:
                            _TextNode("span", label)
                            if is_active:
                                ui.icon("chevron_right", size="18px").classes("text-[#d12800]")


class Footer(ui.element):
    """UNDP Footer (Official Blue or Black variant, with optional compact low-height mode)."""

    def __init__(
        self,
        *,
        brand_lines: tuple[str, str] = ("United Nations", "Development Programme"),
        links: list[tuple[str, str]] | None = None,
        social_links: list[tuple[str, str]] | None = None,
        copyright_text: str = "© United Nations Development Programme",
        variant: Literal["blue", "black"] = "blue",
        compact: bool = False,
        logo_src: str = UNDP_LOGO_WHITE,
    ) -> None:
        super().__init__(tag="footer")
        classes = ["undp-footer"]
        if variant == "black":
            classes.append("undp-footer--black")
        if compact:
            classes.append("undp-footer--compact")
        self.classes(" ".join(classes))

        footer_links = links or [
            ("About UNDP", "https://www.undp.org/about-us"),
            ("Terms of Use", "https://www.undp.org/copyright-terms-use"),
            ("Privacy Policy", "https://www.undp.org/privacy-policy"),
        ]

        with self:
            with ui.element("div").classes("undp-footer__inner"):
                with ui.element("div").classes("undp-footer__top"):
                    with ui.element("div").classes("undp-footer__brand"):
                        with ui.link(target="https://www.undp.org", new_tab=True).style("line-height: 0;"):
                            ui.element("img").props(f'src="{logo_src}" alt="UNDP Logo"').classes("undp-footer__logo")
                        with ui.element("div").classes("undp-footer__name"):
                            _TextNode("div", brand_lines[0])
                            _TextNode("div", brand_lines[1])

                    if social_links:
                        with ui.row().classes("items-center gap-4"):
                            for name, url in social_links:
                                ui.link(name, url, new_tab=True).classes("undp-footer__link text-xs uppercase font-bold tracking-wider")

                with ui.element("div").classes("undp-footer__bottom"):
                    _TextNode("span", copyright_text)
                    with ui.element("nav").classes("undp-footer__links"):
                        for label, url in footer_links:
                            ui.link(label, url, new_tab=url.startswith("http")).classes("undp-footer__link")
