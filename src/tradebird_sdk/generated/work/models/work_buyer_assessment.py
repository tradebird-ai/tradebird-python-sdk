from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.work_buyer_assessment_decision import WorkBuyerAssessmentDecision

T = TypeVar("T", bound="WorkBuyerAssessment")


@_attrs_define
class WorkBuyerAssessment:
    """Concise factual assessment evidence, not private chain-of-thought. Buyer identity/context and assessing work are
    supplied by Tradebird, never arguments.

        Attributes:
            rule (str):
            revision (str):
            decision (WorkBuyerAssessmentDecision):
            evidence (str):
    """

    rule: str
    revision: str
    decision: WorkBuyerAssessmentDecision
    evidence: str

    def to_dict(self) -> dict[str, Any]:
        rule = self.rule

        revision = self.revision

        decision = self.decision.value

        evidence = self.evidence

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "rule": rule,
                "revision": revision,
                "decision": decision,
                "evidence": evidence,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        rule = d.pop("rule")

        revision = d.pop("revision")

        decision = WorkBuyerAssessmentDecision(d.pop("decision"))

        evidence = d.pop("evidence")

        work_buyer_assessment = cls(
            rule=rule,
            revision=revision,
            decision=decision,
            evidence=evidence,
        )

        return work_buyer_assessment
