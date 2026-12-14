
from nicegui import ui
from typing import Callable
from insightshub.ui.tokens import _TextNode, ACCENT_HEX, AccentColor
from insightshub.ui.primitives import CtaButton, CtaLink




# ---------------------------------------------------------------------------
# 4. Step 2: Cards
# ---------------------------------------------------------------------------
class ContentCard(ui.element):
    """UNDP Content Card with top black rule and full-card accent hover flip."""

    def __init__(
        self,
        *,
        tag: str,
        title: str,
        description: str | None = None,
        image_src: str | None = None,
        cta_label: str = "READ MORE",
        accent: AccentColor | None = None,
        on_click: Callable | None = None,
    ) -> None:
        super().__init__(tag="article")
        self.classes("undp-content-card")
        if accent:
            self.style(f"--card-accent: {ACCENT_HEX[accent]};")

        with self:
            with ui.element("div"):
                _TextNode("div", tag).classes("undp-card-tag")
                if image_src:
                    ui.element("img").classes("undp-content-card__img").props(
                        f'src="{image_src}" alt="{title}"'
                    )
                self.title_el = _TextNode("h3", title).classes("undp-content-card__title")
                if description:
                    self.desc_el = _TextNode("p", description).classes("undp-content-card__desc")

            _TextNode("span", cta_label).classes("undp-cta-link")

        if on_click:
            self.on("click", on_click)


class PagewideFeaturedContentCard(ui.element):
    """UNDP Pagewide Featured Content Card (2-column spotlight)."""

    def __init__(
        self,
        *,
        tag: str,
        title: str,
        description: str,
        image_src: str,
        cta_label: str = "READ MORE",
        on_click: Callable | None = None,
    ) -> None:
        super().__init__(tag="section")
        self.classes("undp-wide-card")
        with self:
            _TextNode("div", tag).classes("undp-card-tag")
            with ui.element("div").classes("undp-wide-card__grid"):
                with ui.element("div"):
                    _TextNode("h2", title).classes("undp-wide-card__title")
                    _TextNode("p", description).classes("undp-wide-card__desc")
                    CtaButton(cta_label, variant="primary", arrow=True, on_click=on_click)
                ui.element("img").classes("undp-wide-card__img").props(
                    f'src="{image_src}" alt="{title}"'
                )


class FeaturedCard(ui.element):
    """UNDP Featured Card with split media and editorial block."""

    def __init__(
        self,
        *,
        tag: str,
        title: str,
        description: str,
        image_src: str,
        cta_label: str = "READ MORE",
        on_click: Callable | None = None,
    ) -> None:
        super().__init__(tag="article")
        self.classes("undp-featured-card")
        with self:
            ui.element("img").classes("undp-featured-card__img").props(
                f'src="{image_src}" alt="{title}"'
            )
            with ui.element("div").classes("undp-featured-card__body"):
                with ui.element("div"):
                    _TextNode("div", tag).classes("undp-card-tag")
                    _TextNode("h3", title).classes("undp-content-card__title")
                    _TextNode("p", description).classes("undp-content-card__desc")
                CtaLink(cta_label, on_click=on_click)


class DownloadCard(ui.element):
    """UNDP Download Card for publications and datasets."""

    def __init__(
        self,
        *,
        title: str,
        file_format: str = "PDF",
        file_size: str | None = None,
        image_src: str | None = None,
        cta_label: str = "DOWNLOAD",
        on_click: Callable | None = None,
    ) -> None:
        super().__init__(tag="article")
        self.classes("undp-download-card")
        meta = f"{file_format} · {file_size}" if file_size else file_format
        with self:
            with ui.element("div"):
                if image_src:
                    ui.element("img").classes("undp-download-card__img").props(
                        f'src="{image_src}" alt="{title}"'
                    )
                _TextNode("div", meta).classes("undp-card-tag").style("color: var(--undp-gray-600);")
                _TextNode("h4", title).classes("undp-content-card__title")
            _TextNode("span", cta_label).classes("undp-cta-link")
        if on_click:
            self.on("click", on_click)


class BioCard(ui.element):
    """UNDP Bio Card for team and specialist profiles."""

    def __init__(
        self,
        *,
        name: str,
        role: str,
        image_src: str,
        on_click: Callable | None = None,
    ) -> None:
        super().__init__(tag="article")
        self.classes("undp-bio-card")
        with self:
            ui.element("img").classes("undp-bio-card__img").props(f'src="{image_src}" alt="{name}"')
            with ui.element("div").classes("undp-bio-card__body"):
                _TextNode("h4", name).style("font-size: 1.125rem; font-weight: 700; margin: 0 0 0.25rem 0;")
                _TextNode("p", role).style("font-size: 0.9rem; color: var(--undp-gray-600); margin: 0;")
        if on_click:
            self.on("click", on_click)


class ImageRevealCard(ui.element):
    """UNDP Image Reveal Card (overlays summary and CTA on hover)."""

    def __init__(
        self,
        *,
        tag: str,
        title: str,
        description: str,
        image_src: str,
        cta_label: str = "READ MORE",
        on_click: Callable | None = None,
    ) -> None:
        super().__init__(tag="article")
        self.classes("undp-reveal-card")
        with self:
            ui.element("img").classes("undp-reveal-card__img").props(f'src="{image_src}" alt="{title}"')
            with ui.element("div").classes("undp-reveal-card__overlay"):
                _TextNode("div", tag).classes("undp-card-tag")
                _TextNode("h3", title).style("font-size: 1.375rem; font-weight: 700; margin: 0;")
                _TextNode("p", description).classes("undp-reveal-card__desc")
                _TextNode("span", cta_label).classes("undp-cta-link")
        if on_click:
            self.on("click", on_click)


class StatsCard(ui.element):
    """UNDP KPI / Impact Stat Card with reactive .set_value()."""

    def __init__(
        self,
        *,
        value: str,
        title: str,
        description: str | None = None,
        accent: AccentColor | None = None,
    ) -> None:
        super().__init__(tag="article")
        self.classes("undp-stats-card")
        if accent:
            self.style(f"--card-accent: {ACCENT_HEX[accent]};")
        with self:
            self.value_el = _TextNode("div", value).classes("undp-stats-card__value")
            _TextNode("h4", title).style("font-size: 1.125rem; font-weight: 700; margin: 0 0 0.5rem 0;")
            if description:
                _TextNode("p", description).style("font-size: 0.925rem; color: var(--undp-gray-600); margin: 0;")

    def set_value(self, value: str) -> None:
        self.value_el.text = value
