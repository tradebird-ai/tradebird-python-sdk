from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.source_selection import SourceSelection


T = TypeVar("T", bound="SourceSelectionRequest")


@_attrs_define
class SourceSelectionRequest:
    """
    Attributes:
        selection (SourceSelection): Kind-specific validation is enforced by the source driver. Website is a single
            public URL; connected locations are stable provider item IDs, never authenticated arbitrary URLs.
        cursor (str | Unset):
    """

    selection: SourceSelection
    cursor: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        selection = self.selection.to_dict()

        cursor = self.cursor

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "selection": selection,
            }
        )
        if cursor is not UNSET:
            field_dict["cursor"] = cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.source_selection import SourceSelection  # noqa: PLC0415

        d = dict(src_dict)
        selection = SourceSelection.from_dict(d.pop("selection"))

        cursor = d.pop("cursor", UNSET)

        source_selection_request = cls(
            selection=selection,
            cursor=cursor,
        )

        return source_selection_request
