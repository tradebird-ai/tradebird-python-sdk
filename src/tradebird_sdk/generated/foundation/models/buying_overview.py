from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.buying_overview_status import BuyingOverviewStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="BuyingOverview")


@_attrs_define
class BuyingOverview:
    """
    Attributes:
        id (UUID):
        buying_space_id (UUID):
        trigger_message_id (UUID):
        status (BuyingOverviewStatus):
        reason (str):
        created_at (datetime.datetime):
        agent_run_id (UUID | Unset):
        knowledge_id (UUID | Unset):
    """

    id: UUID
    buying_space_id: UUID
    trigger_message_id: UUID
    status: BuyingOverviewStatus
    reason: str
    created_at: datetime.datetime
    agent_run_id: UUID | Unset = UNSET
    knowledge_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        buying_space_id = str(self.buying_space_id)

        trigger_message_id = str(self.trigger_message_id)

        status = self.status.value

        reason = self.reason

        created_at = self.created_at.isoformat()

        agent_run_id: str | Unset = UNSET
        if not isinstance(self.agent_run_id, Unset):
            agent_run_id = str(self.agent_run_id)

        knowledge_id: str | Unset = UNSET
        if not isinstance(self.knowledge_id, Unset):
            knowledge_id = str(self.knowledge_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "buying_space_id": buying_space_id,
                "trigger_message_id": trigger_message_id,
                "status": status,
                "reason": reason,
                "created_at": created_at,
            }
        )
        if agent_run_id is not UNSET:
            field_dict["agent_run_id"] = agent_run_id
        if knowledge_id is not UNSET:
            field_dict["knowledge_id"] = knowledge_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        buying_space_id = UUID(d.pop("buying_space_id"))

        trigger_message_id = UUID(d.pop("trigger_message_id"))

        status = BuyingOverviewStatus(d.pop("status"))

        reason = d.pop("reason")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        _agent_run_id = d.pop("agent_run_id", UNSET)
        agent_run_id: UUID | Unset
        if isinstance(_agent_run_id, Unset):
            agent_run_id = UNSET
        else:
            agent_run_id = UUID(_agent_run_id)

        _knowledge_id = d.pop("knowledge_id", UNSET)
        knowledge_id: UUID | Unset
        if isinstance(_knowledge_id, Unset):
            knowledge_id = UNSET
        else:
            knowledge_id = UUID(_knowledge_id)

        buying_overview = cls(
            id=id,
            buying_space_id=buying_space_id,
            trigger_message_id=trigger_message_id,
            status=status,
            reason=reason,
            created_at=created_at,
            agent_run_id=agent_run_id,
            knowledge_id=knowledge_id,
        )

        buying_overview.additional_properties = d
        return buying_overview

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
