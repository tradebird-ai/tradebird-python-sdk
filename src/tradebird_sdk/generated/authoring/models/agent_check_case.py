from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.agent_check_case_assessment import AgentCheckCaseAssessment
from ..models.agent_check_case_key import AgentCheckCaseKey
from ..types import UNSET, Unset

T = TypeVar("T", bound="AgentCheckCase")


@_attrs_define
class AgentCheckCase:
    """
    Attributes:
        key (AgentCheckCaseKey):
        expectation (str):
        outcome (str):
        assessment (AgentCheckCaseAssessment):
        test_job_id (UUID | Unset):
    """

    key: AgentCheckCaseKey
    expectation: str
    outcome: str
    assessment: AgentCheckCaseAssessment
    test_job_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        key = self.key.value

        expectation = self.expectation

        outcome = self.outcome

        assessment = self.assessment.value

        test_job_id: str | Unset = UNSET
        if not isinstance(self.test_job_id, Unset):
            test_job_id = str(self.test_job_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "expectation": expectation,
                "outcome": outcome,
                "assessment": assessment,
            }
        )
        if test_job_id is not UNSET:
            field_dict["test_job_id"] = test_job_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = AgentCheckCaseKey(d.pop("key"))

        expectation = d.pop("expectation")

        outcome = d.pop("outcome")

        assessment = AgentCheckCaseAssessment(d.pop("assessment"))

        _test_job_id = d.pop("test_job_id", UNSET)
        test_job_id: UUID | Unset
        if isinstance(_test_job_id, Unset):
            test_job_id = UNSET
        else:
            test_job_id = UUID(_test_job_id)

        agent_check_case = cls(
            key=key,
            expectation=expectation,
            outcome=outcome,
            assessment=assessment,
            test_job_id=test_job_id,
        )

        return agent_check_case
