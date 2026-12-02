from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="WorkDiagnosticReceipt")


@_attrs_define
class WorkDiagnosticReceipt:
    """
    Attributes:
        accepted (int):
        duplicates (int):
        dropped (int):
    """

    accepted: int
    duplicates: int
    dropped: int

    def to_dict(self) -> dict[str, Any]:
        accepted = self.accepted

        duplicates = self.duplicates

        dropped = self.dropped

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "accepted": accepted,
                "duplicates": duplicates,
                "dropped": dropped,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        accepted = d.pop("accepted")

        duplicates = d.pop("duplicates")

        dropped = d.pop("dropped")

        work_diagnostic_receipt = cls(
            accepted=accepted,
            duplicates=duplicates,
            dropped=dropped,
        )

        return work_diagnostic_receipt
