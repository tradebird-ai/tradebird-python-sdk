from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.access_resource_reference_kind import AccessResourceReferenceKind

T = TypeVar("T", bound="AccessResourceReference")


@_attrs_define
class AccessResourceReference:
    """
    Attributes:
        id (UUID):
        name (str):
        kind (AccessResourceReferenceKind):
    """

    id: UUID
    name: str
    kind: AccessResourceReferenceKind

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        kind = self.kind.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        kind = AccessResourceReferenceKind(d.pop("kind"))

        access_resource_reference = cls(
            id=id,
            name=name,
            kind=kind,
        )

        return access_resource_reference
