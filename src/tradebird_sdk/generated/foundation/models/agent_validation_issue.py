from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.agent_validation_issue_code import AgentValidationIssueCode

T = TypeVar("T", bound="AgentValidationIssue")


@_attrs_define
class AgentValidationIssue:
    """
    Attributes:
        path (str):
        code (AgentValidationIssueCode):
    """

    path: str
    code: AgentValidationIssueCode

    def to_dict(self) -> dict[str, Any]:
        path = self.path

        code = self.code.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "path": path,
                "code": code,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        path = d.pop("path")

        code = AgentValidationIssueCode(d.pop("code"))

        agent_validation_issue = cls(
            path=path,
            code=code,
        )

        return agent_validation_issue
