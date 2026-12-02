from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.source_item import SourceItem
    from ..models.source_selection import SourceSelection


T = TypeVar("T", bound="SourceSelectionPreview")


@_attrs_define
class SourceSelectionPreview:
    """
    Attributes:
        items (list[SourceItem]):
        supports_updates (bool):
        has_more (bool):
        selection (SourceSelection | Unset): Kind-specific validation is enforced by the source driver. Website is a
            single public URL; connected locations are stable provider item IDs, never authenticated arbitrary URLs.
        next_cursor (str | Unset):
    """

    items: list[SourceItem]
    supports_updates: bool
    has_more: bool
    selection: SourceSelection | Unset = UNSET
    next_cursor: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        supports_updates = self.supports_updates

        has_more = self.has_more

        selection: dict[str, Any] | Unset = UNSET
        if not isinstance(self.selection, Unset):
            selection = self.selection.to_dict()

        next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "items": items,
                "supports_updates": supports_updates,
                "has_more": has_more,
            }
        )
        if selection is not UNSET:
            field_dict["selection"] = selection
        if next_cursor is not UNSET:
            field_dict["next_cursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.source_item import SourceItem  # noqa: PLC0415
        from ..models.source_selection import SourceSelection  # noqa: PLC0415

        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = SourceItem.from_dict(items_item_data)

            items.append(items_item)

        supports_updates = d.pop("supports_updates")

        has_more = d.pop("has_more")

        _selection = d.pop("selection", UNSET)
        selection: SourceSelection | Unset
        if isinstance(_selection, Unset):
            selection = UNSET
        else:
            selection = SourceSelection.from_dict(_selection)

        next_cursor = d.pop("next_cursor", UNSET)

        source_selection_preview = cls(
            items=items,
            supports_updates=supports_updates,
            has_more=has_more,
            selection=selection,
            next_cursor=next_cursor,
        )

        return source_selection_preview
