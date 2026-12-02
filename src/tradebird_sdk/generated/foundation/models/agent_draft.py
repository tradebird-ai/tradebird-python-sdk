from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.agent_candidate import AgentCandidate


T = TypeVar("T", bound="AgentDraft")


@_attrs_define
class AgentDraft:
    """
    Attributes:
        agent_id (UUID):
        edit_token (UUID):
        candidate (AgentCandidate):
        updated_at (datetime.datetime):
    """

    agent_id: UUID
    edit_token: UUID
    candidate: AgentCandidate
    updated_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        agent_id = str(self.agent_id)

        edit_token = str(self.edit_token)

        candidate = self.candidate.to_dict()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agent_id": agent_id,
                "edit_token": edit_token,
                "candidate": candidate,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_candidate import AgentCandidate  # noqa: PLC0415

        d = dict(src_dict)
        agent_id = UUID(d.pop("agent_id"))

        edit_token = UUID(d.pop("edit_token"))

        candidate = AgentCandidate.from_dict(d.pop("candidate"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        agent_draft = cls(
            agent_id=agent_id,
            edit_token=edit_token,
            candidate=candidate,
            updated_at=updated_at,
        )

        return agent_draft
