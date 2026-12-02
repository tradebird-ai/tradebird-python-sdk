from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.api_key_resource_grant_access_level import APIKeyResourceGrantAccessLevel
from ..models.api_key_resource_grant_resource_kind import APIKeyResourceGrantResourceKind

T = TypeVar("T", bound="APIKeyResourceGrant")


@_attrs_define
class APIKeyResourceGrant:
    """A current resource ceiling. Received knowledge_share grants permit read only and do not grant the source workspace.
    Conversation-bound shares also require a session grant and conversations:read.

        Attributes:
            resource_kind (APIKeyResourceGrantResourceKind):
            resource_id (UUID):
            access_level (APIKeyResourceGrantAccessLevel):
    """

    resource_kind: APIKeyResourceGrantResourceKind
    resource_id: UUID
    access_level: APIKeyResourceGrantAccessLevel

    def to_dict(self) -> dict[str, Any]:
        resource_kind = self.resource_kind.value

        resource_id = str(self.resource_id)

        access_level = self.access_level.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "resource_kind": resource_kind,
                "resource_id": resource_id,
                "access_level": access_level,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        resource_kind = APIKeyResourceGrantResourceKind(d.pop("resource_kind"))

        resource_id = UUID(d.pop("resource_id"))

        access_level = APIKeyResourceGrantAccessLevel(d.pop("access_level"))

        api_key_resource_grant = cls(
            resource_kind=resource_kind,
            resource_id=resource_id,
            access_level=access_level,
        )

        return api_key_resource_grant
