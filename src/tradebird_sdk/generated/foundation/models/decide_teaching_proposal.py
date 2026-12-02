from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.decide_teaching_proposal_decision import DecideTeachingProposalDecision
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.teaching_change import TeachingChange


T = TypeVar("T", bound="DecideTeachingProposal")


@_attrs_define
class DecideTeachingProposal:
    """
    Attributes:
        decision (DecideTeachingProposalDecision):
        change (TeachingChange | Unset):
    """

    decision: DecideTeachingProposalDecision
    change: TeachingChange | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        decision = self.decision.value

        change: dict[str, Any] | Unset = UNSET
        if not isinstance(self.change, Unset):
            change = self.change.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "decision": decision,
            }
        )
        if change is not UNSET:
            field_dict["change"] = change

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.teaching_change import TeachingChange  # noqa: PLC0415

        d = dict(src_dict)
        decision = DecideTeachingProposalDecision(d.pop("decision"))

        _change = d.pop("change", UNSET)
        change: TeachingChange | Unset
        if isinstance(_change, Unset):
            change = UNSET
        else:
            change = TeachingChange.from_dict(_change)

        decide_teaching_proposal = cls(
            decision=decision,
            change=change,
        )

        return decide_teaching_proposal
