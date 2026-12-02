from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.participant_change_action import ParticipantChangeAction

T = TypeVar("T", bound="ParticipantChange")


@_attrs_define
class ParticipantChange:
    """
    Attributes:
        user_id (UUID):
        action (ParticipantChangeAction):
    """

    user_id: UUID
    action: ParticipantChangeAction

    def to_dict(self) -> dict[str, Any]:
        user_id = str(self.user_id)

        action = self.action.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "user_id": user_id,
                "action": action,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        user_id = UUID(d.pop("user_id"))

        action = ParticipantChangeAction(d.pop("action"))

        participant_change = cls(
            user_id=user_id,
            action=action,
        )

        return participant_change
