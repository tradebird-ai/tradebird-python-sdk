from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ReplyDecision")


@_attrs_define
class ReplyDecision:
    """
    Attributes:
        fingerprint (str):
        approved (bool):
    """

    fingerprint: str
    approved: bool

    def to_dict(self) -> dict[str, Any]:
        fingerprint = self.fingerprint

        approved = self.approved

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "fingerprint": fingerprint,
                "approved": approved,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        fingerprint = d.pop("fingerprint")

        approved = d.pop("approved")

        reply_decision = cls(
            fingerprint=fingerprint,
            approved=approved,
        )

        return reply_decision
