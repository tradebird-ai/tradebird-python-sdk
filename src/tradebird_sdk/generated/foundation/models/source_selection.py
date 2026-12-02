from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.source_selection_kind import SourceSelectionKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="SourceSelection")


@_attrs_define
class SourceSelection:
    """Kind-specific validation is enforced by the source driver. Website is a single public URL; connected locations are
    stable provider item IDs, never authenticated arbitrary URLs.

        Attributes:
            kind (SourceSelectionKind):
            location (str):
            include_future_items (bool):
            connection_id (UUID | Unset):
            container_id (str | Unset):
    """

    kind: SourceSelectionKind
    location: str
    include_future_items: bool
    connection_id: UUID | Unset = UNSET
    container_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        location = self.location

        include_future_items = self.include_future_items

        connection_id: str | Unset = UNSET
        if not isinstance(self.connection_id, Unset):
            connection_id = str(self.connection_id)

        container_id = self.container_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "location": location,
                "include_future_items": include_future_items,
            }
        )
        if connection_id is not UNSET:
            field_dict["connection_id"] = connection_id
        if container_id is not UNSET:
            field_dict["container_id"] = container_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = SourceSelectionKind(d.pop("kind"))

        location = d.pop("location")

        include_future_items = d.pop("include_future_items")

        _connection_id = d.pop("connection_id", UNSET)
        connection_id: UUID | Unset
        if isinstance(_connection_id, Unset):
            connection_id = UNSET
        else:
            connection_id = UUID(_connection_id)

        container_id = d.pop("container_id", UNSET)

        source_selection = cls(
            kind=kind,
            location=location,
            include_future_items=include_future_items,
            connection_id=connection_id,
            container_id=container_id,
        )

        return source_selection
