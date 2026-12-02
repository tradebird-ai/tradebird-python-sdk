from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.webhook_lifecycle_data_change import WebhookLifecycleDataChange
from ..models.webhook_lifecycle_data_entity_type import WebhookLifecycleDataEntityType
from ..types import UNSET, Unset

T = TypeVar("T", bound="WebhookLifecycleData")


@_attrs_define
class WebhookLifecycleData:
    """Minimal committed lifecycle metadata. Fetch the current resource through its authorized API. No names, prompts,
    content, credentials or private results are included.

        Attributes:
            entity_type (WebhookLifecycleDataEntityType):
            entity_id (UUID):
            change (WebhookLifecycleDataChange):
            version_id (UUID | Unset):
            agent_publication_id (UUID | Unset): The publication receipt for an agent publication event.
    """

    entity_type: WebhookLifecycleDataEntityType
    entity_id: UUID
    change: WebhookLifecycleDataChange
    version_id: UUID | Unset = UNSET
    agent_publication_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        entity_type = self.entity_type.value

        entity_id = str(self.entity_id)

        change = self.change.value

        version_id: str | Unset = UNSET
        if not isinstance(self.version_id, Unset):
            version_id = str(self.version_id)

        agent_publication_id: str | Unset = UNSET
        if not isinstance(self.agent_publication_id, Unset):
            agent_publication_id = str(self.agent_publication_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "entity_type": entity_type,
                "entity_id": entity_id,
                "change": change,
            }
        )
        if version_id is not UNSET:
            field_dict["version_id"] = version_id
        if agent_publication_id is not UNSET:
            field_dict["agent_publication_id"] = agent_publication_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        entity_type = WebhookLifecycleDataEntityType(d.pop("entity_type"))

        entity_id = UUID(d.pop("entity_id"))

        change = WebhookLifecycleDataChange(d.pop("change"))

        _version_id = d.pop("version_id", UNSET)
        version_id: UUID | Unset
        if isinstance(_version_id, Unset):
            version_id = UNSET
        else:
            version_id = UUID(_version_id)

        _agent_publication_id = d.pop("agent_publication_id", UNSET)
        agent_publication_id: UUID | Unset
        if isinstance(_agent_publication_id, Unset):
            agent_publication_id = UNSET
        else:
            agent_publication_id = UUID(_agent_publication_id)

        webhook_lifecycle_data = cls(
            entity_type=entity_type,
            entity_id=entity_id,
            change=change,
            version_id=version_id,
            agent_publication_id=agent_publication_id,
        )

        return webhook_lifecycle_data
