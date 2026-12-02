from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.webhook_resource_kind import WebhookResourceKind

T = TypeVar("T", bound="WebhookGrantInput")


@_attrs_define
class WebhookGrantInput:
    """
    Attributes:
        kind (WebhookResourceKind): knowledge_collection and document_collection use the workspace ID and include only
            items currently authorized for the bound source and reader. Single knowledge/document kinds use the item ID.
            Collections can observe newly created accessible items; later access never backfills historical audiences.
        resource_id (UUID):
    """

    kind: WebhookResourceKind
    resource_id: UUID

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        resource_id = str(self.resource_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "resource_id": resource_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = WebhookResourceKind(d.pop("kind"))

        resource_id = UUID(d.pop("resource_id"))

        webhook_grant_input = cls(
            kind=kind,
            resource_id=resource_id,
        )

        return webhook_grant_input
