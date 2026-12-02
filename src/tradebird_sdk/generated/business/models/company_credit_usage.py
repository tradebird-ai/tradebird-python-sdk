from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.company_credit_usage_category import CompanyCreditUsageCategory

T = TypeVar("T", bound="CompanyCreditUsage")


@_attrs_define
class CompanyCreditUsage:
    """
    Attributes:
        category (CompanyCreditUsageCategory):
        used_microcredits (int):
    """

    category: CompanyCreditUsageCategory
    used_microcredits: int

    def to_dict(self) -> dict[str, Any]:
        category = self.category.value

        used_microcredits = self.used_microcredits

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "category": category,
                "used_microcredits": used_microcredits,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        category = CompanyCreditUsageCategory(d.pop("category"))

        used_microcredits = d.pop("used_microcredits")

        company_credit_usage = cls(
            category=category,
            used_microcredits=used_microcredits,
        )

        return company_credit_usage
