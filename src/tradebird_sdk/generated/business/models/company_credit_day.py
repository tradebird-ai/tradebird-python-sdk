from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.company_credit_day_category import CompanyCreditDayCategory

T = TypeVar("T", bound="CompanyCreditDay")


@_attrs_define
class CompanyCreditDay:
    """
    Attributes:
        day (datetime.datetime):
        category (CompanyCreditDayCategory):
        used_microcredits (int):
    """

    day: datetime.datetime
    category: CompanyCreditDayCategory
    used_microcredits: int

    def to_dict(self) -> dict[str, Any]:
        day = self.day.isoformat()

        category = self.category.value

        used_microcredits = self.used_microcredits

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "day": day,
                "category": category,
                "used_microcredits": used_microcredits,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        day = datetime.datetime.fromisoformat(d.pop("day"))

        category = CompanyCreditDayCategory(d.pop("category"))

        used_microcredits = d.pop("used_microcredits")

        company_credit_day = cls(
            day=day,
            category=category,
            used_microcredits=used_microcredits,
        )

        return company_credit_day
