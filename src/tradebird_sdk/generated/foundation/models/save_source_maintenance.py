from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.save_source_maintenance_mode import SaveSourceMaintenanceMode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.source_selection import SourceSelection


T = TypeVar("T", bound="SaveSourceMaintenance")


@_attrs_define
class SaveSourceMaintenance:
    """
    Attributes:
        title (str):
        selection (SourceSelection): Kind-specific validation is enforced by the source driver. Website is a single
            public URL; connected locations are stable provider item IDs, never authenticated arbitrary URLs.
        mode (SaveSourceMaintenanceMode):
        parent_id (UUID | Unset): Existing writable Knowledge destination. Omitted uses the person's private location.
    """

    title: str
    selection: SourceSelection
    mode: SaveSourceMaintenanceMode
    parent_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        title = self.title

        selection = self.selection.to_dict()

        mode = self.mode.value

        parent_id: str | Unset = UNSET
        if not isinstance(self.parent_id, Unset):
            parent_id = str(self.parent_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "title": title,
                "selection": selection,
                "mode": mode,
            }
        )
        if parent_id is not UNSET:
            field_dict["parent_id"] = parent_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.source_selection import SourceSelection  # noqa: PLC0415

        d = dict(src_dict)
        title = d.pop("title")

        selection = SourceSelection.from_dict(d.pop("selection"))

        mode = SaveSourceMaintenanceMode(d.pop("mode"))

        _parent_id = d.pop("parent_id", UNSET)
        parent_id: UUID | Unset
        if isinstance(_parent_id, Unset):
            parent_id = UNSET
        else:
            parent_id = UUID(_parent_id)

        save_source_maintenance = cls(
            title=title,
            selection=selection,
            mode=mode,
            parent_id=parent_id,
        )

        return save_source_maintenance
