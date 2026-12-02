from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.company_lead_day import CompanyLeadDay


T = TypeVar("T", bound="CompanyLeadOverview")


@_attrs_define
class CompanyLeadOverview:
    """
    Attributes:
        enabled (bool):
        budget_eur_cents (int):
        revision (int):
        used_eur_cents (int):
        remaining_eur_cents (int):
        unbilled_eur_cents (int):
        period_start (datetime.datetime):
        period_end (datetime.datetime):
        payment_attention (bool):
        price_eur_cents (int):
        threshold_eur_cents (int):
        days (list[CompanyLeadDay]): Released buyer contacts grouped by UTC date over the last 30 days.
        waiting_count (int):
        free_lead_used (bool):
    """

    enabled: bool
    budget_eur_cents: int
    revision: int
    used_eur_cents: int
    remaining_eur_cents: int
    unbilled_eur_cents: int
    period_start: datetime.datetime
    period_end: datetime.datetime
    payment_attention: bool
    price_eur_cents: int
    threshold_eur_cents: int
    days: list[CompanyLeadDay]
    waiting_count: int
    free_lead_used: bool

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        budget_eur_cents = self.budget_eur_cents

        revision = self.revision

        used_eur_cents = self.used_eur_cents

        remaining_eur_cents = self.remaining_eur_cents

        unbilled_eur_cents = self.unbilled_eur_cents

        period_start = self.period_start.isoformat()

        period_end = self.period_end.isoformat()

        payment_attention = self.payment_attention

        price_eur_cents = self.price_eur_cents

        threshold_eur_cents = self.threshold_eur_cents

        days = []
        for days_item_data in self.days:
            days_item = days_item_data.to_dict()
            days.append(days_item)

        waiting_count = self.waiting_count

        free_lead_used = self.free_lead_used

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "enabled": enabled,
                "budget_eur_cents": budget_eur_cents,
                "revision": revision,
                "used_eur_cents": used_eur_cents,
                "remaining_eur_cents": remaining_eur_cents,
                "unbilled_eur_cents": unbilled_eur_cents,
                "period_start": period_start,
                "period_end": period_end,
                "payment_attention": payment_attention,
                "price_eur_cents": price_eur_cents,
                "threshold_eur_cents": threshold_eur_cents,
                "days": days,
                "waiting_count": waiting_count,
                "free_lead_used": free_lead_used,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.company_lead_day import CompanyLeadDay  # noqa: PLC0415

        d = dict(src_dict)
        enabled = d.pop("enabled")

        budget_eur_cents = d.pop("budget_eur_cents")

        revision = d.pop("revision")

        used_eur_cents = d.pop("used_eur_cents")

        remaining_eur_cents = d.pop("remaining_eur_cents")

        unbilled_eur_cents = d.pop("unbilled_eur_cents")

        period_start = datetime.datetime.fromisoformat(d.pop("period_start"))

        period_end = datetime.datetime.fromisoformat(d.pop("period_end"))

        payment_attention = d.pop("payment_attention")

        price_eur_cents = d.pop("price_eur_cents")

        threshold_eur_cents = d.pop("threshold_eur_cents")

        days = []
        _days = d.pop("days")
        for days_item_data in _days:
            days_item = CompanyLeadDay.from_dict(days_item_data)

            days.append(days_item)

        waiting_count = d.pop("waiting_count")

        free_lead_used = d.pop("free_lead_used")

        company_lead_overview = cls(
            enabled=enabled,
            budget_eur_cents=budget_eur_cents,
            revision=revision,
            used_eur_cents=used_eur_cents,
            remaining_eur_cents=remaining_eur_cents,
            unbilled_eur_cents=unbilled_eur_cents,
            period_start=period_start,
            period_end=period_end,
            payment_attention=payment_attention,
            price_eur_cents=price_eur_cents,
            threshold_eur_cents=threshold_eur_cents,
            days=days,
            waiting_count=waiting_count,
            free_lead_used=free_lead_used,
        )

        return company_lead_overview
