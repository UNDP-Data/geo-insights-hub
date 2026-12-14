from nicegui import ui
from typing import Callable, Any,Literal
from insightshub.ui.tokens import _TextNode,  AccentColor, ACCENT_HEX
from dataclasses import dataclass
from insightshub.ui.primitives import CtaButton

# ---------------------------------------------------------------------------
# 8. Step 6: Disclosure, Overlays & Editorial
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class DownloadAsset:
    """Single downloadable file entry for DownloadModal."""

    label: str
    file_format: str = "PDF"
    file_size: str | None = None
    on_download: Callable | None = None


@dataclass(frozen=True)
class StatItem:
    """Single metric item inside a Stats strip."""

    value: str
    title: str
    description: str | None = None
    accent: AccentColor | None = None


class Accordion(ui.element):
    """UNDP expandable Accordion supporting single- or multi-expand mode and
    arbitrary nested NiceGUI children inside each panel."""

    def __init__(self, *, multi_expand: bool = False) -> None:
        super().__init__(tag="div")
        self.classes("undp-accordion")
        self._multi_expand = multi_expand
        self._items: list[dict[str, Any]] = []

    def add_item(
        self,
        title: str,
        body: str | None = None,
        *,
        expanded: bool = False,
    ) -> ui.element:
        """Add an accordion section and return its panel container for `with` nesting."""
        with self:
            with ui.element("div").classes("undp-accordion__item"):
                trigger = ui.element("button").classes("undp-accordion__trigger").props(
                    f'type="button" aria-expanded="{"true" if expanded else "false"}"'
                )
                with trigger:
                    _TextNode("span", title)
                    icon_el = _TextNode("span", "−" if expanded else "+").classes("undp-accordion__icon")

                panel = ui.element("div").classes("undp-accordion__panel")
                panel.set_visibility(expanded)
                if body is not None:
                    with panel:
                        _TextNode("p", body).style("margin: 0;")

        record = {"open": expanded, "trigger": trigger, "icon": icon_el, "panel": panel}
        self._items.append(record)
        trigger.on("click", lambda r=record: self._toggle(r))
        return panel

    def _set_state(self, record: dict[str, Any], is_open: bool) -> None:
        record["open"] = is_open
        record["panel"].set_visibility(is_open)
        record["icon"].text = "−" if is_open else "+"
        record["trigger"].props(f'aria-expanded="{"true" if is_open else "false"}"')

    def _toggle(self, target: dict[str, Any]) -> None:
        next_state = not target["open"]
        if next_state and not self._multi_expand:
            for item in self._items:
                if item is not target and item["open"]:
                    self._set_state(item, False)
        self._set_state(target, next_state)

    def expand_all(self) -> None:
        for item in self._items:
            self._set_state(item, True)

    def collapse_all(self) -> None:
        for item in self._items:
            self._set_state(item, False)


class Modal:
    """UNDP square-cornered Modal dialog with top accent rule, body slot, and footer slot."""

    def __init__(
        self,
        title: str,
        *,
        eyebrow: str | None = None,
        wide: bool = False,
        persistent: bool = False,
        accent: AccentColor = "blue",
    ) -> None:
        self.dialog = ui.dialog()
        if persistent:
            self.dialog.props("persistent")

        with self.dialog:
            card_cls = "undp-modal undp-modal--wide" if wide else "undp-modal"
            with ui.element("div").classes(card_cls).style(f"--modal-accent: {ACCENT_HEX[accent]};"):
                with ui.element("div").classes("undp-modal__header"):
                    with ui.element("div"):
                        if eyebrow:
                            _TextNode("div", eyebrow).classes("undp-card-tag").style(
                                f"color: {ACCENT_HEX[accent]}; margin-bottom: 0.35rem;"
                            )
                        self.title_el = _TextNode("h3", title).style(
                            "margin: 0; font-size: 1.5rem; font-weight: 700; line-height: 1.2;"
                        )
                    ui.button(icon="close", on_click=self.close).props("flat round dense").classes("text-black")

                self.body = ui.element("div").classes("undp-modal__body")
                self.footer = ui.element("div").classes("undp-modal__footer")

    def open(self) -> None:
        self.dialog.open()

    def close(self) -> None:
        self.dialog.close()


class DownloadModal(Modal):
    """UNDP Publication / Dataset Download Modal with asset list and metadata badges."""

    def __init__(
        self,
        title: str,
        *,
        description: str | None = None,
        assets: list[DownloadAsset],
        eyebrow: str = "PUBLICATION & DATA DOWNLOAD",
        accent: AccentColor = "blue",
    ) -> None:
        super().__init__(title, eyebrow=eyebrow, wide=False, accent=accent)

        with self.body:
            if description:
                _TextNode("p", description).style(
                    "margin: 0; font-size: 0.975rem; line-height: 1.6; color: var(--undp-gray-600);"
                )
            for asset in assets:
                meta = f"{asset.file_format} · {asset.file_size}" if asset.file_size else asset.file_format
                with ui.element("div").classes("undp-download-row"):
                    with ui.element("div"):
                        _TextNode("div", asset.label).style("font-weight: 700; font-size: 0.95rem;")
                        _TextNode("div", meta).style(
                            "font-size: 0.75rem; font-weight: 700; letter-spacing: 0.05em; "
                            "text-transform: uppercase; color: var(--undp-gray-600); margin-top: 0.2rem;"
                        )
                    CtaButton(
                        "DOWNLOAD",
                        variant="primary",
                        small=True,
                        arrow=False,
                        on_click=asset.on_download,
                    )

        with self.footer:
            CtaButton("CLOSE", variant="secondary", small=True, arrow=False, on_click=self.close)


class Stats(ui.element):
    """UNDP Multi-Column Impact & Key Figures strip with reactive .set_value()."""

    def __init__(self, items: list[StatItem | tuple[str, str, str | None]]) -> None:
        super().__init__(tag="section")
        normalized: list[StatItem] = [
            it if isinstance(it, StatItem) else StatItem(value=it[0], title=it[1], description=it[2] if len(it) > 2 else None)
            for it in items
        ]
        cols = max(1, min(len(normalized), 4))
        self.classes("undp-stats-strip").style(f"grid-template-columns: repeat({cols}, minmax(0, 1fr));")
        self._value_nodes: list[_TextNode] = []

        with self:
            for item in normalized:
                col_el = ui.element("div").classes("undp-stats-strip__item")
                if item.accent:
                    col_el.style(f"--stat-accent: {ACCENT_HEX[item.accent]};")
                with col_el:
                    num_node = _TextNode("div", item.value).classes("undp-stats-strip__number")
                    self._value_nodes.append(num_node)
                    _TextNode("h4", item.title).style("margin: 0; font-size: 1.0625rem; font-weight: 700;")
                    if item.description:
                        _TextNode("p", item.description).style(
                            "margin: 0; font-size: 0.9rem; line-height: 1.5; color: var(--undp-gray-600);"
                        )

    def set_value(self, index: int, value: str) -> None:
        if 0 <= index < len(self._value_nodes):
            self._value_nodes[index].text = value


class AuthorSummary(ui.element):
    """UNDP Editorial Author / Contributor byline and bio summary."""

    def __init__(
        self,
        *,
        name: str,
        role: str,
        avatar_src: str | None = None,
        published_date: str | None = None,
        bio: str | None = None,
        on_click: Callable | None = None,
    ) -> None:
        super().__init__(tag="div")
        self.classes("undp-author")
        if on_click:
            self.classes("cursor-pointer")
            self.on("click", on_click)

        with self:
            if avatar_src:
                ui.element("img").classes("undp-author__avatar").props(f'src="{avatar_src}" alt="{name}"')
            with ui.element("div").style("display: flex; flex-direction: column; gap: 0.25rem;"):
                if published_date:
                    _TextNode("span", published_date).classes("undp-card-tag").style(
                        "color: var(--undp-gray-600); margin-bottom: 0.15rem;"
                    )
                _TextNode("h4", name).style("margin: 0; font-size: 1.125rem; font-weight: 700;")
                _TextNode("div", role).style("font-size: 0.9rem; font-weight: 600; color: var(--undp-blue);")
                if bio:
                    _TextNode("p", bio).style(
                        "margin: 0.45rem 0 0 0; font-size: 0.925rem; line-height: 1.55; color: var(--undp-gray-600);"
                    )


class Blockquote(ui.element):
    """UNDP Editorial Pull-Quote with 5px left accent bar and attribution."""

    def __init__(
        self,
        quote: str,
        *,
        author: str,
        role: str | None = None,
        accent: AccentColor = "blue",
    ) -> None:
        super().__init__(tag="blockquote")
        self.classes("undp-blockquote").style(f"--quote-accent: {ACCENT_HEX[accent]};")
        with self:
            _TextNode("p", f"“{quote}”").classes("undp-blockquote__text")
            cite_text = f"— {author}, {role}" if role else f"— {author}"
            _TextNode("cite", cite_text).classes("undp-blockquote__cite")


class UndpTable(ui.element):
    """UNDP Data Table backed by NiceGUI's reactive ui.table with square institutional styling."""

    def __init__(
        self,
        *,
        columns: list[dict[str, Any] | tuple[str, str] | str],
        rows: list[dict[str, Any]],
        row_key: str = "id",
        pagination: int | None = None,
        on_row_click: Callable[[dict[str, Any]], Any] | None = None,
    ) -> None:
        super().__init__(tag="div")
        self.classes("w-full")

        normalized_cols: list[dict[str, Any]] = []
        for col in columns:
            if isinstance(col, dict):
                normalized_cols.append(col)
            elif isinstance(col, tuple):
                field, label = col
                normalized_cols.append({"name": field, "label": label, "field": field, "align": "left", "sortable": True})
            else:
                normalized_cols.append({"name": col, "label": col.replace("_", " ").title(), "field": col, "align": "left", "sortable": True})

        with self:
            self.table = ui.table(
                columns=normalized_cols,
                rows=rows,
                row_key=row_key,
                pagination=pagination,
            ).classes("undp-table")

        if on_row_click:
            self.table.on("rowClick", lambda e: on_row_click(e.args[1]))

    @property
    def rows(self) -> list[dict[str, Any]]:
        return self.table.rows

    def update_rows(self, rows: list[dict[str, Any]]) -> None:
        self.table.update_rows(rows)


class Alert(ui.element):
    """UNDP Status Callout / Alert Banner (info, success, warning, error)."""

    _VARIANT_META: dict[str, tuple[str, str]] = {
        "info": ("#006eb5", "info"),
        "success": ("#008556", "check_circle"),
        "warning": ("#d97706", "warning"),
        "error": ("#d12800", "lock_outline"),
    }

    def __init__(
        self,
        *,
        title: str,
        message: str,
        variant: Literal["info", "success", "warning", "error"] = "info",
        eyebrow: str | None = None,
        cta_label: str | None = None,
        on_cta_click: Callable | None = None,
        dismissible: bool = False,
    ) -> None:
        super().__init__(tag="div")
        color_hex, icon_name = self._VARIANT_META[variant]
        self.classes("undp-alert").style(f"--alert-accent: {color_hex};")

        with self:
            with ui.row().classes("items-start gap-4 no-wrap"):
                ui.icon(icon_name, size="26px").style(f"color: {color_hex}; margin-top: 0.15rem; flex-shrink: 0;")
                with ui.element("div").style("display: flex; flex-direction: column; gap: 0.35rem;"):
                    if eyebrow:
                        _TextNode("div", eyebrow).classes("undp-card-tag").style(
                            f"color: {color_hex}; margin-bottom: 0.1rem;"
                        )
                    _TextNode("h4", title).style("margin: 0; font-size: 1.125rem; font-weight: 700;")
                    _TextNode("p", message).style(
                        "margin: 0; font-size: 0.9375rem; line-height: 1.55; color: var(--undp-gray-600);"
                    )
                    if cta_label:
                        with ui.row().classes("mt-2"):
                            CtaButton(
                                cta_label,
                                variant="secondary" if variant != "error" else "primary",
                                small=True,
                                on_click=on_cta_click,
                            )

            if dismissible:
                ui.button(icon="close", on_click=lambda: self.set_visibility(False)).props("flat round dense").classes("text-black")