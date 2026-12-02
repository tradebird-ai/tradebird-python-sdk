from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.authoring_publication_agent_state import AuthoringPublicationAgentState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_candidate import AgentCandidate


T = TypeVar("T", bound="AuthoringPublicationAgent")


@_attrs_define
class AuthoringPublicationAgent:
    """
    Attributes:
        key (str):
        agent_id (UUID):
        creating (bool):
        candidate (AgentCandidate):
        state (AuthoringPublicationAgentState):
        message (str):
        revision_id (UUID | Unset):
    """

    key: str
    agent_id: UUID
    creating: bool
    candidate: AgentCandidate
    state: AuthoringPublicationAgentState
    message: str
    revision_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        agent_id = str(self.agent_id)

        creating = self.creating

        candidate = self.candidate.to_dict()

        state = self.state.value

        message = self.message

        revision_id: str | Unset = UNSET
        if not isinstance(self.revision_id, Unset):
            revision_id = str(self.revision_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "agent_id": agent_id,
                "creating": creating,
                "candidate": candidate,
                "state": state,
                "message": message,
            }
        )
        if revision_id is not UNSET:
            field_dict["revision_id"] = revision_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_candidate import AgentCandidate  # noqa: PLC0415

        d = dict(src_dict)
        key = d.pop("key")

        agent_id = UUID(d.pop("agent_id"))

        creating = d.pop("creating")

        candidate = AgentCandidate.from_dict(d.pop("candidate"))

        state = AuthoringPublicationAgentState(d.pop("state"))

        message = d.pop("message")

        _revision_id = d.pop("revision_id", UNSET)
        revision_id: UUID | Unset
        if isinstance(_revision_id, Unset):
            revision_id = UNSET
        else:
            revision_id = UUID(_revision_id)

        authoring_publication_agent = cls(
            key=key,
            agent_id=agent_id,
            creating=creating,
            candidate=candidate,
            state=state,
            message=message,
            revision_id=revision_id,
        )

        return authoring_publication_agent
