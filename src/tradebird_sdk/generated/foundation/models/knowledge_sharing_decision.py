from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.knowledge_sharing_decision_decision import KnowledgeSharingDecisionDecision

T = TypeVar("T", bound="KnowledgeSharingDecision")


@_attrs_define
class KnowledgeSharingDecision:
    """
    Attributes:
        decision (KnowledgeSharingDecisionDecision):
    """

    decision: KnowledgeSharingDecisionDecision

    def to_dict(self) -> dict[str, Any]:
        decision = self.decision.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "decision": decision,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        decision = KnowledgeSharingDecisionDecision(d.pop("decision"))

        knowledge_sharing_decision = cls(
            decision=decision,
        )

        return knowledge_sharing_decision
