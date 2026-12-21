from nicegui import ui
from typing import Callable, Any
from insightshub.ui.tokens import _TextNode,  AccentColor
from insightshub.ui.primitives import CtaLink, Chip

# ---------------------------------------------------------------------------
# 5. Step 3: Forms & Filters
# ---------------------------------------------------------------------------
class TextInput(ui.element):
    """UNDP square-bordered text input with uppercase tracked label."""

    def __init__(
        self,
        label: str,
        *,
        placeholder: str = "",
        value: str = "",
        hint: str | None = None,
        on_change: Callable | None = None,
    ) -> None:
        super().__init__(tag="div")
        self.classes("undp-field-group")
        with self:
            _TextNode("label", label).classes("undp-field-label")
            self.input = (
                ui.input(placeholder=placeholder, value=value, on_change=on_change)
                .props("outlined dense square")
                .classes("undp-field w-full")
            )
            if hint:
                _TextNode("span", hint).classes("undp-field-hint")

    @property
    def value(self) -> str:
        return self.input.value or ""

    @value.setter
    def value(self, val: str) -> None:
        self.input.set_value(val)


class TextArea(ui.element):
    """UNDP square-bordered multi-line text area."""

    def __init__(
        self,
        label: str,
        *,
        placeholder: str = "",
        value: str = "",
        rows: int = 3,
        on_change: Callable | None = None,
    ) -> None:
        super().__init__(tag="div")
        self.classes("undp-field-group")
        with self:
            _TextNode("label", label).classes("undp-field-label")
            self.input = (
                ui.textarea(placeholder=placeholder, value=value, on_change=on_change)
                .props(f"outlined square rows={rows}")
                .classes("undp-field w-full")
            )

    @property
    def value(self) -> str:
        return self.input.value or ""

    @value.setter
    def value(self, val: str) -> None:
        self.input.set_value(val)


class Checkbox(ui.checkbox):
    """UNDP square checkbox with brand accent color."""

    def __init__(
        self,
        label: str,
        *,
        value: bool = False,
        accent: AccentColor = "blue",
        on_change: Callable | None = None,
    ) -> None:
        super().__init__(text=label, value=value, on_change=on_change)
        color_prop = "secondary" if accent == "red" else "primary"
        self.props(f'color="{color_prop}"').classes("undp-checkbox")


class RadioGroup(ui.element):
    """UNDP radio group with uppercase title and horizontal/vertical layout."""

    def __init__(
        self,
        label: str,
        options: list[str] | dict[Any, str],
        *,
        value: Any = None,
        inline: bool = True,
        on_change: Callable | None = None,
    ) -> None:
        super().__init__(tag="div")
        self.classes("undp-field-group")
        with self:
            _TextNode("label", label).classes("undp-field-label")
            self.radio = ui.radio(options=options, value=value, on_change=on_change).props(
                "inline color=primary" if inline else "color=primary"
            )

    @property
    def value(self) -> Any:
        return self.radio.value


class CustomSelect(ui.element):
    """UNDP single-select dropdown with square control and reactive .value."""

    def __init__(
        self,
        label: str,
        options: list[str] | dict[Any, str],
        *,
        value: Any = None,
        clearable: bool = False,
        on_change: Callable | None = None,
    ) -> None:
        super().__init__(tag="div")
        self.classes("undp-field-group")
        props = "outlined dense square"
        if clearable:
            props += " clearable"
        with self:
            _TextNode("label", label).classes("undp-field-label")
            self.select = (
                ui.select(options=options, value=value, on_change=on_change)
                .props(props)
                .classes("undp-field w-full")
            )

    @property
    def value(self) -> Any:
        return self.select.value

    @value.setter
    def value(self, val: Any) -> None:
        self.select.set_value(val)


class MultiSelect(ui.element):
    """UNDP multi-select dropdown rendering removable category chips."""

    def __init__(
        self,
        label: str,
        options: list[str] | dict[Any, str],
        *,
        value: list[Any] | None = None,
        on_change: Callable | None = None,
    ) -> None:
        super().__init__(tag="div")
        self.classes("undp-field-group")
        with self:
            _TextNode("label", label).classes("undp-field-label")
            self.select = (
                ui.select(options=options, value=value or [], multiple=True, on_change=on_change)
                .props("outlined dense square use-chips")
                .classes("undp-field w-full")
            )

    @property
    def value(self) -> list[Any]:
        return list(self.select.value or [])

    @value.setter
    def value(self, val: list[Any]) -> None:
        self.select.set_value(val)


class ExpandSearch(ui.element):
    """UNDP search bar with search icon, instant clear button, and Enter/change callback."""

    def __init__(
        self,
        placeholder: str = "Search datasets, apps, and briefs...",
        *,
        value: str = "",
        on_search: Callable[[str], Any] | None = None,
    ) -> None:
        super().__init__(tag="div")
        self.classes("w-full")
        self._on_search = on_search
        with self:
            self.input = (
                ui.input(
                    placeholder=placeholder,
                    value=value,
                    on_change=lambda e: self._emit(e.value or ""),
                )
                .props("outlined dense square clearable")
                .classes("undp-field w-full")
            )
            with self.input.add_slot("prepend"):
                ui.icon("search").classes("text-black")
            self.input.on("keydown.enter", lambda: self._emit(self.value))

    def _emit(self, query: str) -> None:
        if self._on_search:
            self._on_search(query)

    @property
    def value(self) -> str:
        return self.input.value or ""

    @value.setter
    def value(self, val: str) -> None:
        self.input.set_value(val)


class FilterSearchBar(ui.element):
    """UNDP Filter & Search Bar combining keyword search, multi-select facets,
    removable active filter chips, and one-click reset."""

    def __init__(
        self,
        *,
        facets: dict[str, list[str]],
        search_placeholder: str = "Search by keyword...",
        on_filter: Callable[[dict[str, Any]], Any] | None = None,
    ) -> None:
        super().__init__(tag="section")
        self.classes("undp-filter-bar w-full")
        self._on_filter = on_filter
        self._selects: dict[str, MultiSelect] = {}

        with self:
            cols = min(len(facets) + 1, 4)
            with ui.grid(columns=cols).classes("w-full gap-4 items-end"):
                with ui.element("div").classes("undp-field-group"):
                    _TextNode("label", "KEYWORD SEARCH").classes("undp-field-label")
                    self.search = ExpandSearch(
                        placeholder=search_placeholder,
                        on_search=lambda _: self._notify(),
                    )

                for facet_name, options in facets.items():
                    self._selects[facet_name] = MultiSelect(
                        facet_name,
                        options,
                        on_change=lambda _: self._notify(),
                    )

            self._chips_row = ui.row().classes("w-full items-center gap-2 flex-wrap")

    def state(self) -> dict[str, Any]:
        return {
            "query": self.search.value.strip(),
            "filters": {k: sel.value for k, sel in self._selects.items() if sel.value},
        }

    def reset(self) -> None:
        self.search.value = ""
        for sel in self._selects.values():
            sel.value = []
        self._notify()

    def _remove_value(self, facet: str, item: str) -> None:
        current = [v for v in self._selects[facet].value if v != item]
        self._selects[facet].value = current

    def _notify(self) -> None:
        current = self.state()
        self._chips_row.clear()
        has_active = bool(current["query"] or current["filters"])
        if has_active:
            with self._chips_row:
                if current["query"]:
                    Chip(
                        f'Search: "{current["query"]}"',
                        on_remove=lambda: setattr(self.search, "value", ""),
                    )
                for facet, values in current["filters"].items():
                    for val in values:
                        Chip(
                            f"{facet}: {val}",
                            on_remove=lambda f=facet, v=val: self._remove_value(f, v),
                        )
                CtaLink("Clear All", on_click=self.reset).style("margin-left: 0.5rem;")

        if self._on_filter:
            self._on_filter(current)
