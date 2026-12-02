from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.inspection_map_node_kind import InspectionMapNodeKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="InspectionMapNode")


@_attrs_define
class InspectionMapNode:
    """
    Attributes:
        id (str):
        kind (InspectionMapNodeKind):
        label (str):
        resource_id (UUID | Unset):
        revision_id (UUID | Unset):
        version_id (UUID | Unset):
        status (str | Unset):
    """

    id: str
    kind: InspectionMapNodeKind
    label: str
    resource_id: UUID | Unset = UNSET
    revision_id: UUID | Unset = UNSET
    version_id: UUID | Unset = UNSET
    status: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        kind = self.kind.value

        label = self.label

        resource_id: str | Unset = UNSET
        if not isinstance(self.resource_id, Unset):
            resource_id = str(self.resource_id)

        revision_id: str | Unset = UNSET
        if not isinstance(self.revision_id, Unset):
            revision_id = str(self.revision_id)

        version_id: str | Unset = UNSET
        if not isinstance(self.version_id, Unset):
            version_id = str(self.version_id)

        status = self.status

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "label": label,
            }
        )
        if resource_id is not UNSET:
            field_dict["resource_id"] = resource_id
        if revision_id is not UNSET:
            field_dict["revision_id"] = revision_id
        if version_id is not UNSET:
            field_dict["version_id"] = version_id
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        kind = InspectionMapNodeKind(d.pop("kind"))

        label = d.pop("label")

        _resource_id = d.pop("resource_id", UNSET)
        resource_id: UUID | Unset
        if isinstance(_resource_id, Unset):
            resource_id = UNSET
        else:
            resource_id = UUID(_resource_id)

        _revision_id = d.pop("revision_id", UNSET)
        revision_id: UUID | Unset
        if isinstance(_revision_id, Unset):
            revision_id = UNSET
        else:
            revision_id = UUID(_revision_id)

        _version_id = d.pop("version_id", UNSET)
        version_id: UUID | Unset
        if isinstance(_version_id, Unset):
            version_id = UNSET
        else:
            version_id = UUID(_version_id)

        status = d.pop("status", UNSET)

        inspection_map_node = cls(
            id=id,
            kind=kind,
            label=label,
            resource_id=resource_id,
            revision_id=revision_id,
            version_id=version_id,
            status=status,
        )

        return inspection_map_node
