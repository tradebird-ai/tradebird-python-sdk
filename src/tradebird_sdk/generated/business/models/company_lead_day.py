from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="CompanyLeadDay")


@_attrs_define
class CompanyLeadDay:
    """
    Attributes:
        day (str): UTC release date in YYYY-MM-DD format.
        free (int): Includes existing contacts shared at no charge.
        paid (int):
    """

    day: str
    free: int
    paid: int

    def to_dict(self) -> dict[str, Any]:
        day = self.day

        free = self.free

        paid = self.paid

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "day": day,
                "free": free,
                "paid": paid,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        day = d.pop("day")

        free = d.pop("free")

        paid = d.pop("paid")

        company_lead_day = cls(
            day=day,
            free=free,
            paid=paid,
        )

        return company_lead_day
