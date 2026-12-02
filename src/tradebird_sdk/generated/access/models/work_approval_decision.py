from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="WorkApprovalDecision")


@_attrs_define
class WorkApprovalDecision:
    """
    Attributes:
        approved (bool):
        request_key (str): A key for this decision. Reuse it with the same decision after an uncertain response.
    """

    approved: bool
    request_key: str

    def to_dict(self) -> dict[str, Any]:
        approved = self.approved

        request_key = self.request_key

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "approved": approved,
                "request_key": request_key,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        approved = d.pop("approved")

        request_key = d.pop("request_key")

        work_approval_decision = cls(
            approved=approved,
            request_key=request_key,
        )

        return work_approval_decision
