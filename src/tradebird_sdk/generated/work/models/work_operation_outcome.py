from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.work_operation_outcome_status import WorkOperationOutcomeStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.work_operation_outcome_result import WorkOperationOutcomeResult


T = TypeVar("T", bound="WorkOperationOutcome")


@_attrs_define
class WorkOperationOutcome:
    """
    Attributes:
        status (WorkOperationOutcomeStatus):
        evidence (str):
        result (WorkOperationOutcomeResult | Unset):
    """

    status: WorkOperationOutcomeStatus
    evidence: str
    result: WorkOperationOutcomeResult | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        evidence = self.evidence

        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "status": status,
                "evidence": evidence,
            }
        )
        if result is not UNSET:
            field_dict["result"] = result

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.work_operation_outcome_result import (
            WorkOperationOutcomeResult,  # noqa: PLC0415
        )

        d = dict(src_dict)
        status = WorkOperationOutcomeStatus(d.pop("status"))

        evidence = d.pop("evidence")

        _result = d.pop("result", UNSET)
        result: WorkOperationOutcomeResult | Unset
        if isinstance(_result, Unset):
            result = UNSET
        else:
            result = WorkOperationOutcomeResult.from_dict(_result)

        work_operation_outcome = cls(
            status=status,
            evidence=evidence,
            result=result,
        )

        return work_operation_outcome
