from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.work_buyer_assessment_receipt_decision import WorkBuyerAssessmentReceiptDecision

T = TypeVar("T", bound="WorkBuyerAssessmentReceipt")


@_attrs_define
class WorkBuyerAssessmentReceipt:
    """
    Attributes:
        id (UUID):
        rule (str):
        revision (str):
        decision (WorkBuyerAssessmentReceiptDecision):
    """

    id: UUID
    rule: str
    revision: str
    decision: WorkBuyerAssessmentReceiptDecision

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        rule = self.rule

        revision = self.revision

        decision = self.decision.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "rule": rule,
                "revision": revision,
                "decision": decision,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        rule = d.pop("rule")

        revision = d.pop("revision")

        decision = WorkBuyerAssessmentReceiptDecision(d.pop("decision"))

        work_buyer_assessment_receipt = cls(
            id=id,
            rule=rule,
            revision=revision,
            decision=decision,
        )

        return work_buyer_assessment_receipt
