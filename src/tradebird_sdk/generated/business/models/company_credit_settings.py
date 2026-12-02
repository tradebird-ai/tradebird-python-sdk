from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="CompanyCreditSettings")


@_attrs_define
class CompanyCreditSettings:
    """
    Attributes:
        spending_cap_microcredits (int | None):
        auto_top_up_enabled (bool):
        auto_top_up_threshold_microcredits (int):
        auto_top_up_credits (int):
        auto_top_up_limit_eur_cents (int):
    """

    spending_cap_microcredits: int | None
    auto_top_up_enabled: bool
    auto_top_up_threshold_microcredits: int
    auto_top_up_credits: int
    auto_top_up_limit_eur_cents: int

    def to_dict(self) -> dict[str, Any]:
        spending_cap_microcredits: int | None
        spending_cap_microcredits = self.spending_cap_microcredits

        auto_top_up_enabled = self.auto_top_up_enabled

        auto_top_up_threshold_microcredits = self.auto_top_up_threshold_microcredits

        auto_top_up_credits = self.auto_top_up_credits

        auto_top_up_limit_eur_cents = self.auto_top_up_limit_eur_cents

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "spending_cap_microcredits": spending_cap_microcredits,
                "auto_top_up_enabled": auto_top_up_enabled,
                "auto_top_up_threshold_microcredits": auto_top_up_threshold_microcredits,
                "auto_top_up_credits": auto_top_up_credits,
                "auto_top_up_limit_eur_cents": auto_top_up_limit_eur_cents,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_spending_cap_microcredits(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        spending_cap_microcredits = _parse_spending_cap_microcredits(
            d.pop("spending_cap_microcredits")
        )

        auto_top_up_enabled = d.pop("auto_top_up_enabled")

        auto_top_up_threshold_microcredits = d.pop("auto_top_up_threshold_microcredits")

        auto_top_up_credits = d.pop("auto_top_up_credits")

        auto_top_up_limit_eur_cents = d.pop("auto_top_up_limit_eur_cents")

        company_credit_settings = cls(
            spending_cap_microcredits=spending_cap_microcredits,
            auto_top_up_enabled=auto_top_up_enabled,
            auto_top_up_threshold_microcredits=auto_top_up_threshold_microcredits,
            auto_top_up_credits=auto_top_up_credits,
            auto_top_up_limit_eur_cents=auto_top_up_limit_eur_cents,
        )

        return company_credit_settings
