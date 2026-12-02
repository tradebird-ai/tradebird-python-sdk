from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.agent_validation_issue import AgentValidationIssue


T = TypeVar("T", bound="AgentValidation")


@_attrs_define
class AgentValidation:
    """
    Attributes:
        valid (bool):
        issues (list[AgentValidationIssue]):
    """

    valid: bool
    issues: list[AgentValidationIssue]

    def to_dict(self) -> dict[str, Any]:
        valid = self.valid

        issues = []
        for issues_item_data in self.issues:
            issues_item = issues_item_data.to_dict()
            issues.append(issues_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "valid": valid,
                "issues": issues,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_validation_issue import AgentValidationIssue  # noqa: PLC0415

        d = dict(src_dict)
        valid = d.pop("valid")

        issues = []
        _issues = d.pop("issues")
        for issues_item_data in _issues:
            issues_item = AgentValidationIssue.from_dict(issues_item_data)

            issues.append(issues_item)

        agent_validation = cls(
            valid=valid,
            issues=issues,
        )

        return agent_validation
