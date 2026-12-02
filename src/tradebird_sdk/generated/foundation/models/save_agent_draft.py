from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_candidate import AgentCandidate


T = TypeVar("T", bound="SaveAgentDraft")


@_attrs_define
class SaveAgentDraft:
    """The first draft omits based_on_edit_token. Subsequent saves require the current token. Publication accepts a
    complete candidate independently of this draft precondition.

        Attributes:
            candidate (AgentCandidate):
            based_on_edit_token (UUID | Unset):
    """

    candidate: AgentCandidate
    based_on_edit_token: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        candidate = self.candidate.to_dict()

        based_on_edit_token: str | Unset = UNSET
        if not isinstance(self.based_on_edit_token, Unset):
            based_on_edit_token = str(self.based_on_edit_token)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "candidate": candidate,
            }
        )
        if based_on_edit_token is not UNSET:
            field_dict["based_on_edit_token"] = based_on_edit_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_candidate import AgentCandidate  # noqa: PLC0415

        d = dict(src_dict)
        candidate = AgentCandidate.from_dict(d.pop("candidate"))

        _based_on_edit_token = d.pop("based_on_edit_token", UNSET)
        based_on_edit_token: UUID | Unset
        if isinstance(_based_on_edit_token, Unset):
            based_on_edit_token = UNSET
        else:
            based_on_edit_token = UUID(_based_on_edit_token)

        save_agent_draft = cls(
            candidate=candidate,
            based_on_edit_token=based_on_edit_token,
        )

        return save_agent_draft
