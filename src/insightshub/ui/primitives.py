from nicegui import ui
from typing import Callable, Literal
from insightshub.ui.tokens import _TextNode, ACCENT_HEX,AccentColor


class PageTitle(ui.element):
    """UNDP Page Title with 4px top accent rule."""

    def __init__(self, title: str, *, subtitle: str | None = None) -> None:
        super().__init__(tag="div")
        self.classes("undp-page-title")
        with self:
            self.title_el = _TextNode("h1", title)
            self.subtitle_el = _TextNode("p", subtitle) if subtitle else None


class Heading(_TextNode):
    """UNDP typographic heading (levels 1–6, with optional oversized display style)."""

    def __init__(
        self,
        text: str,
        *,
        level: Literal[1, 2, 3, 4, 5, 6] = 2,
        big: bool = False,
    ) -> None:
        super().__init__(tag=f"h{level}", text=text)
        self.classes("undp-heading undp-heading--big" if big else "undp-heading")
        if not big:
            sizes = {1: "2.25rem", 2: "1.875rem", 3: "1.5rem", 4: "1.25rem", 5: "1.0625rem", 6: "0.875rem"}
            self.style(f"font-size: {sizes[level]};")


class CtaButton(ui.element):
    """UNDP square-cornered CTA button with optional animated arrow."""

    def __init__(
        self,
        label: str,
        *,
        variant: Literal["primary", "secondary"] = "primary",
        arrow: bool = True,
        small: bool = False,
        on_click: Callable | None = None,
    ) -> None:
        super().__init__(tag="button")
        self.props('type="button"')
        cls = f"undp-btn undp-btn--{variant}"
        if small:
            cls += " undp-btn--small"
        self.classes(cls)
        with self:
            self._label = _TextNode("span", label)
            if arrow:
                ui.element("span").classes("undp-btn__arrow")
        if on_click:
            self.on("click", on_click)

    def set_label(self, text: str) -> None:
        self._label.text = text


class CtaLink(_TextNode):
    """UNDP uppercase inline link with animated red chevron."""

    def __init__(self, label: str, *, on_click: Callable | None = None) -> None:
        super().__init__(tag="a", text=label)
        self.classes("undp-cta-link")
        self.props('href="#"')
        self.on("click.prevent", on_click or (lambda: None))


class Chip(ui.element):
    """UNDP category/filter pill chip with optional remove button."""

    def __init__(
        self,
        label: str,
        *,
        on_click: Callable | None = None,
        on_remove: Callable | None = None,
    ) -> None:
        super().__init__(tag="span")
        self.classes("undp-chip undp-chip--clickable" if on_click else "undp-chip")
        with self:
            self._label = _TextNode("span", label)
            if on_remove:
                close_btn = _TextNode("span", "×").style(
                    "font-weight: 700; font-size: 1rem; line-height: 1; cursor: pointer; padding-left: 0.15rem;"
                )
                close_btn.on("click.stop", on_remove)
        if on_click:
            self.on("click", on_click)
class ProgressBar(ui.element):
    """UNDP horizontal progress bar (0–100%)."""

    def __init__(self, value: float = 0.0, *, accent: AccentColor | None = None) -> None:
        super().__init__(tag="div")
        self.classes("undp-progress")
        if accent:
            self.style(f"--progress-accent: {ACCENT_HEX[accent]};")
        with self:
            self._bar = ui.element("div").classes("undp-progress__bar")
        self.set_value(value)

    def set_value(self, value: float) -> None:
        clamped = max(0.0, min(100.0, float(value)))
        self._bar.style(f"width: {clamped}%;")


class Loader(ui.element):
    """UNDP loading spinner."""

    def __init__(self) -> None:
        super().__init__(tag="div")
        self.classes("undp-loader").props('role="status" aria-label="Loading"')

