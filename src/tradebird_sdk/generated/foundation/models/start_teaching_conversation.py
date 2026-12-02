from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.start_teaching_conversation_mode import StartTeachingConversationMode
from ..types import UNSET, Unset

T = TypeVar("T", bound="StartTeachingConversation")


@_attrs_define
class StartTeachingConversation:
    """
    Attributes:
        mode (StartTeachingConversationMode):
        observation_id (UUID | Unset):
        snapshot_id (UUID | Unset):
    """

    mode: StartTeachingConversationMode
    observation_id: UUID | Unset = UNSET
    snapshot_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        mode = self.mode.value

        observation_id: str | Unset = UNSET
        if not isinstance(self.observation_id, Unset):
            observation_id = str(self.observation_id)

        snapshot_id: str | Unset = UNSET
        if not isinstance(self.snapshot_id, Unset):
            snapshot_id = str(self.snapshot_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "mode": mode,
            }
        )
        if observation_id is not UNSET:
            field_dict["observation_id"] = observation_id
        if snapshot_id is not UNSET:
            field_dict["snapshot_id"] = snapshot_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        mode = StartTeachingConversationMode(d.pop("mode"))

        _observation_id = d.pop("observation_id", UNSET)
        observation_id: UUID | Unset
        if isinstance(_observation_id, Unset):
            observation_id = UNSET
        else:
            observation_id = UUID(_observation_id)

        _snapshot_id = d.pop("snapshot_id", UNSET)
        snapshot_id: UUID | Unset
        if isinstance(_snapshot_id, Unset):
            snapshot_id = UNSET
        else:
            snapshot_id = UUID(_snapshot_id)

        start_teaching_conversation = cls(
            mode=mode,
            observation_id=observation_id,
            snapshot_id=snapshot_id,
        )

        return start_teaching_conversation
