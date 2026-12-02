from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.agent_sharing_grant import AgentSharingGrant
    from ..models.agent_sharing_item import AgentSharingItem


T = TypeVar("T", bound="AgentSharingItems")


@_attrs_define
class AgentSharingItems:
    """
    Attributes:
        agent_id (UUID):
        revision_id (UUID):
        items (list[AgentSharingItem]):
        grants (list[AgentSharingGrant]):
    """

    agent_id: UUID
    revision_id: UUID
    items: list[AgentSharingItem]
    grants: list[AgentSharingGrant]

    def to_dict(self) -> dict[str, Any]:
        agent_id = str(self.agent_id)

        revision_id = str(self.revision_id)

        items = []
        for items_item_data in self.items:
            items_item = items_item_data.to_dict()
            items.append(items_item)

        grants = []
        for grants_item_data in self.grants:
            grants_item = grants_item_data.to_dict()
            grants.append(grants_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agent_id": agent_id,
                "revision_id": revision_id,
                "items": items,
                "grants": grants,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_sharing_grant import AgentSharingGrant  # noqa: PLC0415
        from ..models.agent_sharing_item import AgentSharingItem  # noqa: PLC0415

        d = dict(src_dict)
        agent_id = UUID(d.pop("agent_id"))

        revision_id = UUID(d.pop("revision_id"))

        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = AgentSharingItem.from_dict(items_item_data)

            items.append(items_item)

        grants = []
        _grants = d.pop("grants")
        for grants_item_data in _grants:
            grants_item = AgentSharingGrant.from_dict(grants_item_data)

            grants.append(grants_item)

        agent_sharing_items = cls(
            agent_id=agent_id,
            revision_id=revision_id,
            items=items,
            grants=grants,
        )

        return agent_sharing_items
