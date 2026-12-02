from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_candidate import AgentCandidate


T = TypeVar("T", bound="AgentExport")


@_attrs_define
class AgentExport:
    """
    Attributes:
        agent_id (UUID):
        name (str):
        candidate (AgentCandidate):
        active_revision_id (UUID | Unset):
        draft_edit_token (UUID | Unset):
    """

    agent_id: UUID
    name: str
    candidate: AgentCandidate
    active_revision_id: UUID | Unset = UNSET
    draft_edit_token: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        agent_id = str(self.agent_id)

        name = self.name

        candidate = self.candidate.to_dict()

        active_revision_id: str | Unset = UNSET
        if not isinstance(self.active_revision_id, Unset):
            active_revision_id = str(self.active_revision_id)

        draft_edit_token: str | Unset = UNSET
        if not isinstance(self.draft_edit_token, Unset):
            draft_edit_token = str(self.draft_edit_token)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agent_id": agent_id,
                "name": name,
                "candidate": candidate,
            }
        )
        if active_revision_id is not UNSET:
            field_dict["active_revision_id"] = active_revision_id
        if draft_edit_token is not UNSET:
            field_dict["draft_edit_token"] = draft_edit_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_candidate import AgentCandidate  # noqa: PLC0415

        d = dict(src_dict)
        agent_id = UUID(d.pop("agent_id"))

        name = d.pop("name")

        candidate = AgentCandidate.from_dict(d.pop("candidate"))

        _active_revision_id = d.pop("active_revision_id", UNSET)
        active_revision_id: UUID | Unset
        if isinstance(_active_revision_id, Unset):
            active_revision_id = UNSET
        else:
            active_revision_id = UUID(_active_revision_id)

        _draft_edit_token = d.pop("draft_edit_token", UNSET)
        draft_edit_token: UUID | Unset
        if isinstance(_draft_edit_token, Unset):
            draft_edit_token = UNSET
        else:
            draft_edit_token = UUID(_draft_edit_token)

        agent_export = cls(
            agent_id=agent_id,
            name=name,
            candidate=candidate,
            active_revision_id=active_revision_id,
            draft_edit_token=draft_edit_token,
        )

        return agent_export
