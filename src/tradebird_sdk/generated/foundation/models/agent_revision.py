from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.agent_revision_kind import AgentRevisionKind

if TYPE_CHECKING:
    from ..models.agent_candidate import AgentCandidate


T = TypeVar("T", bound="AgentRevision")


@_attrs_define
class AgentRevision:
    """
    Attributes:
        id (UUID):
        agent_id (UUID):
        number (int):
        kind (AgentRevisionKind):
        candidate (AgentCandidate):
        created_at (datetime.datetime):
    """

    id: UUID
    agent_id: UUID
    number: int
    kind: AgentRevisionKind
    candidate: AgentCandidate
    created_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        agent_id = str(self.agent_id)

        number = self.number

        kind = self.kind.value

        candidate = self.candidate.to_dict()

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "agent_id": agent_id,
                "number": number,
                "kind": kind,
                "candidate": candidate,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_candidate import AgentCandidate  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        agent_id = UUID(d.pop("agent_id"))

        number = d.pop("number")

        kind = AgentRevisionKind(d.pop("kind"))

        candidate = AgentCandidate.from_dict(d.pop("candidate"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        agent_revision = cls(
            id=id,
            agent_id=agent_id,
            number=number,
            kind=kind,
            candidate=candidate,
            created_at=created_at,
        )

        return agent_revision
