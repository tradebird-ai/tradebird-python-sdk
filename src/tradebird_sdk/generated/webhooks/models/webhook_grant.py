from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.webhook_resource_kind import WebhookResourceKind

T = TypeVar("T", bound="WebhookGrant")


@_attrs_define
class WebhookGrant:
    """
    Attributes:
        id (UUID):
        kind (WebhookResourceKind): knowledge_collection and document_collection use the workspace ID and include only
            items currently authorized for the bound source and reader. Single knowledge/document kinds use the item ID.
            Collections can observe newly created accessible items; later access never backfills historical audiences.
        resource_id (UUID):
        created_at (datetime.datetime):
    """

    id: UUID
    kind: WebhookResourceKind
    resource_id: UUID
    created_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        kind = self.kind.value

        resource_id = str(self.resource_id)

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "resource_id": resource_id,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        kind = WebhookResourceKind(d.pop("kind"))

        resource_id = UUID(d.pop("resource_id"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        webhook_grant = cls(
            id=id,
            kind=kind,
            resource_id=resource_id,
            created_at=created_at,
        )

        return webhook_grant
