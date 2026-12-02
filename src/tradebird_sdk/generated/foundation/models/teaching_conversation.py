from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.teaching_conversation_mode import TeachingConversationMode
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.teaching_message import TeachingMessage


T = TypeVar("T", bound="TeachingConversation")


@_attrs_define
class TeachingConversation:
    """
    Attributes:
        id (UUID):
        agent_id (UUID):
        mode (TeachingConversationMode):
        messages (list[TeachingMessage]):
        created_at (datetime.datetime):
        snapshot_id (UUID | Unset):
        agent_run_id (UUID | Unset):
    """

    id: UUID
    agent_id: UUID
    mode: TeachingConversationMode
    messages: list[TeachingMessage]
    created_at: datetime.datetime
    snapshot_id: UUID | Unset = UNSET
    agent_run_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        agent_id = str(self.agent_id)

        mode = self.mode.value

        messages = []
        for messages_item_data in self.messages:
            messages_item = messages_item_data.to_dict()
            messages.append(messages_item)

        created_at = self.created_at.isoformat()

        snapshot_id: str | Unset = UNSET
        if not isinstance(self.snapshot_id, Unset):
            snapshot_id = str(self.snapshot_id)

        agent_run_id: str | Unset = UNSET
        if not isinstance(self.agent_run_id, Unset):
            agent_run_id = str(self.agent_run_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "agent_id": agent_id,
                "mode": mode,
                "messages": messages,
                "created_at": created_at,
            }
        )
        if snapshot_id is not UNSET:
            field_dict["snapshot_id"] = snapshot_id
        if agent_run_id is not UNSET:
            field_dict["agent_run_id"] = agent_run_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.teaching_message import TeachingMessage  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        agent_id = UUID(d.pop("agent_id"))

        mode = TeachingConversationMode(d.pop("mode"))

        messages = []
        _messages = d.pop("messages")
        for messages_item_data in _messages:
            messages_item = TeachingMessage.from_dict(messages_item_data)

            messages.append(messages_item)

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        _snapshot_id = d.pop("snapshot_id", UNSET)
        snapshot_id: UUID | Unset
        if isinstance(_snapshot_id, Unset):
            snapshot_id = UNSET
        else:
            snapshot_id = UUID(_snapshot_id)

        _agent_run_id = d.pop("agent_run_id", UNSET)
        agent_run_id: UUID | Unset
        if isinstance(_agent_run_id, Unset):
            agent_run_id = UNSET
        else:
            agent_run_id = UUID(_agent_run_id)

        teaching_conversation = cls(
            id=id,
            agent_id=agent_id,
            mode=mode,
            messages=messages,
            created_at=created_at,
            snapshot_id=snapshot_id,
            agent_run_id=agent_run_id,
        )

        return teaching_conversation
