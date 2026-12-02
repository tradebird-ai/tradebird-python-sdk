from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.company_billing_overview_monthly_credits import CompanyBillingOverviewMonthlyCredits
from ..models.company_billing_overview_plan import CompanyBillingOverviewPlan
from ..models.company_billing_overview_scheduled_monthly_credits import (
    CompanyBillingOverviewScheduledMonthlyCredits,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.company_credit_day import CompanyCreditDay
    from ..models.company_credit_grant import CompanyCreditGrant
    from ..models.company_credit_public_agent import CompanyCreditPublicAgent
    from ..models.company_credit_purchase import CompanyCreditPurchase
    from ..models.company_credit_receipt import CompanyCreditReceipt
    from ..models.company_credit_settings import CompanyCreditSettings
    from ..models.company_credit_storage import CompanyCreditStorage
    from ..models.company_credit_usage import CompanyCreditUsage
    from ..models.company_lead_overview import CompanyLeadOverview
    from ..models.company_plan_change import CompanyPlanChange


T = TypeVar("T", bound="CompanyBillingOverview")


@_attrs_define
class CompanyBillingOverview:
    """
    Attributes:
        monthly_credits (CompanyBillingOverviewMonthlyCredits):
        plan (CompanyBillingOverviewPlan):
        balance_microcredits (int): Unspent, unexpired, unfrozen company credits. Temporary execution holds do not
            reduce this customer-facing balance.
        available_microcredits (int): Credits available for new execution admission after temporary holds. Use
            balance_microcredits for customer-facing balances and automatic top-up thresholds.
        reserved_microcredits (int):
        period_used_microcredits (int):
        period_start (datetime.datetime):
        period_end (datetime.datetime):
        cancel_at_period_end (bool):
        can_manage (bool):
        payments_available (bool):
        settings (CompanyCreditSettings):
        grants (list[CompanyCreditGrant]):
        categories (list[CompanyCreditUsage]):
        days (list[CompanyCreditDay]):
        receipts (list[CompanyCreditReceipt]):
        leads (CompanyLeadOverview | Unset):
        scheduled_monthly_credits (CompanyBillingOverviewScheduledMonthlyCredits | Unset):
        plan_change (CompanyPlanChange | Unset):
        payment_attention (bool | Unset):
        payment_liability_microcredits (int | Unset):
        storage (CompanyCreditStorage | Unset):
        purchases (list[CompanyCreditPurchase] | Unset):
        public_agents (list[CompanyCreditPublicAgent] | Unset):
        payment_recovery_until (datetime.datetime | None | Unset):
    """

    monthly_credits: CompanyBillingOverviewMonthlyCredits
    plan: CompanyBillingOverviewPlan
    balance_microcredits: int
    available_microcredits: int
    reserved_microcredits: int
    period_used_microcredits: int
    period_start: datetime.datetime
    period_end: datetime.datetime
    cancel_at_period_end: bool
    can_manage: bool
    payments_available: bool
    settings: CompanyCreditSettings
    grants: list[CompanyCreditGrant]
    categories: list[CompanyCreditUsage]
    days: list[CompanyCreditDay]
    receipts: list[CompanyCreditReceipt]
    leads: CompanyLeadOverview | Unset = UNSET
    scheduled_monthly_credits: CompanyBillingOverviewScheduledMonthlyCredits | Unset = UNSET
    plan_change: CompanyPlanChange | Unset = UNSET
    payment_attention: bool | Unset = UNSET
    payment_liability_microcredits: int | Unset = UNSET
    storage: CompanyCreditStorage | Unset = UNSET
    purchases: list[CompanyCreditPurchase] | Unset = UNSET
    public_agents: list[CompanyCreditPublicAgent] | Unset = UNSET
    payment_recovery_until: datetime.datetime | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        monthly_credits = self.monthly_credits.value

        plan = self.plan.value

        balance_microcredits = self.balance_microcredits

        available_microcredits = self.available_microcredits

        reserved_microcredits = self.reserved_microcredits

        period_used_microcredits = self.period_used_microcredits

        period_start = self.period_start.isoformat()

        period_end = self.period_end.isoformat()

        cancel_at_period_end = self.cancel_at_period_end

        can_manage = self.can_manage

        payments_available = self.payments_available

        settings = self.settings.to_dict()

        grants = []
        for grants_item_data in self.grants:
            grants_item = grants_item_data.to_dict()
            grants.append(grants_item)

        categories = []
        for categories_item_data in self.categories:
            categories_item = categories_item_data.to_dict()
            categories.append(categories_item)

        days = []
        for days_item_data in self.days:
            days_item = days_item_data.to_dict()
            days.append(days_item)

        receipts = []
        for receipts_item_data in self.receipts:
            receipts_item = receipts_item_data.to_dict()
            receipts.append(receipts_item)

        leads: dict[str, Any] | Unset = UNSET
        if not isinstance(self.leads, Unset):
            leads = self.leads.to_dict()

        scheduled_monthly_credits: int | Unset = UNSET
        if not isinstance(self.scheduled_monthly_credits, Unset):
            scheduled_monthly_credits = self.scheduled_monthly_credits.value

        plan_change: dict[str, Any] | Unset = UNSET
        if not isinstance(self.plan_change, Unset):
            plan_change = self.plan_change.to_dict()

        payment_attention = self.payment_attention

        payment_liability_microcredits = self.payment_liability_microcredits

        storage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.storage, Unset):
            storage = self.storage.to_dict()

        purchases: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.purchases, Unset):
            purchases = []
            for purchases_item_data in self.purchases:
                purchases_item = purchases_item_data.to_dict()
                purchases.append(purchases_item)

        public_agents: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.public_agents, Unset):
            public_agents = []
            for public_agents_item_data in self.public_agents:
                public_agents_item = public_agents_item_data.to_dict()
                public_agents.append(public_agents_item)

        payment_recovery_until: None | str | Unset
        if isinstance(self.payment_recovery_until, Unset):
            payment_recovery_until = UNSET
        elif isinstance(self.payment_recovery_until, datetime.datetime):
            payment_recovery_until = self.payment_recovery_until.isoformat()
        else:
            payment_recovery_until = self.payment_recovery_until

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "monthly_credits": monthly_credits,
                "plan": plan,
                "balance_microcredits": balance_microcredits,
                "available_microcredits": available_microcredits,
                "reserved_microcredits": reserved_microcredits,
                "period_used_microcredits": period_used_microcredits,
                "period_start": period_start,
                "period_end": period_end,
                "cancel_at_period_end": cancel_at_period_end,
                "can_manage": can_manage,
                "payments_available": payments_available,
                "settings": settings,
                "grants": grants,
                "categories": categories,
                "days": days,
                "receipts": receipts,
            }
        )
        if leads is not UNSET:
            field_dict["leads"] = leads
        if scheduled_monthly_credits is not UNSET:
            field_dict["scheduled_monthly_credits"] = scheduled_monthly_credits
        if plan_change is not UNSET:
            field_dict["plan_change"] = plan_change
        if payment_attention is not UNSET:
            field_dict["payment_attention"] = payment_attention
        if payment_liability_microcredits is not UNSET:
            field_dict["payment_liability_microcredits"] = payment_liability_microcredits
        if storage is not UNSET:
            field_dict["storage"] = storage
        if purchases is not UNSET:
            field_dict["purchases"] = purchases
        if public_agents is not UNSET:
            field_dict["public_agents"] = public_agents
        if payment_recovery_until is not UNSET:
            field_dict["payment_recovery_until"] = payment_recovery_until

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.company_credit_day import CompanyCreditDay  # noqa: PLC0415
        from ..models.company_credit_grant import CompanyCreditGrant  # noqa: PLC0415
        from ..models.company_credit_public_agent import CompanyCreditPublicAgent  # noqa: PLC0415
        from ..models.company_credit_purchase import CompanyCreditPurchase  # noqa: PLC0415
        from ..models.company_credit_receipt import CompanyCreditReceipt  # noqa: PLC0415
        from ..models.company_credit_settings import CompanyCreditSettings  # noqa: PLC0415
        from ..models.company_credit_storage import CompanyCreditStorage  # noqa: PLC0415
        from ..models.company_credit_usage import CompanyCreditUsage  # noqa: PLC0415
        from ..models.company_lead_overview import CompanyLeadOverview  # noqa: PLC0415
        from ..models.company_plan_change import CompanyPlanChange  # noqa: PLC0415

        d = dict(src_dict)
        monthly_credits = CompanyBillingOverviewMonthlyCredits(d.pop("monthly_credits"))

        plan = CompanyBillingOverviewPlan(d.pop("plan"))

        balance_microcredits = d.pop("balance_microcredits")

        available_microcredits = d.pop("available_microcredits")

        reserved_microcredits = d.pop("reserved_microcredits")

        period_used_microcredits = d.pop("period_used_microcredits")

        period_start = datetime.datetime.fromisoformat(d.pop("period_start"))

        period_end = datetime.datetime.fromisoformat(d.pop("period_end"))

        cancel_at_period_end = d.pop("cancel_at_period_end")

        can_manage = d.pop("can_manage")

        payments_available = d.pop("payments_available")

        settings = CompanyCreditSettings.from_dict(d.pop("settings"))

        grants = []
        _grants = d.pop("grants")
        for grants_item_data in _grants:
            grants_item = CompanyCreditGrant.from_dict(grants_item_data)

            grants.append(grants_item)

        categories = []
        _categories = d.pop("categories")
        for categories_item_data in _categories:
            categories_item = CompanyCreditUsage.from_dict(categories_item_data)

            categories.append(categories_item)

        days = []
        _days = d.pop("days")
        for days_item_data in _days:
            days_item = CompanyCreditDay.from_dict(days_item_data)

            days.append(days_item)

        receipts = []
        _receipts = d.pop("receipts")
        for receipts_item_data in _receipts:
            receipts_item = CompanyCreditReceipt.from_dict(receipts_item_data)

            receipts.append(receipts_item)

        _leads = d.pop("leads", UNSET)
        leads: CompanyLeadOverview | Unset
        if isinstance(_leads, Unset):
            leads = UNSET
        else:
            leads = CompanyLeadOverview.from_dict(_leads)

        _scheduled_monthly_credits = d.pop("scheduled_monthly_credits", UNSET)
        scheduled_monthly_credits: CompanyBillingOverviewScheduledMonthlyCredits | Unset
        if isinstance(_scheduled_monthly_credits, Unset):
            scheduled_monthly_credits = UNSET
        else:
            scheduled_monthly_credits = CompanyBillingOverviewScheduledMonthlyCredits(
                _scheduled_monthly_credits
            )

        _plan_change = d.pop("plan_change", UNSET)
        plan_change: CompanyPlanChange | Unset
        if isinstance(_plan_change, Unset):
            plan_change = UNSET
        else:
            plan_change = CompanyPlanChange.from_dict(_plan_change)

        payment_attention = d.pop("payment_attention", UNSET)

        payment_liability_microcredits = d.pop("payment_liability_microcredits", UNSET)

        _storage = d.pop("storage", UNSET)
        storage: CompanyCreditStorage | Unset
        if isinstance(_storage, Unset):
            storage = UNSET
        else:
            storage = CompanyCreditStorage.from_dict(_storage)

        _purchases = d.pop("purchases", UNSET)
        purchases: list[CompanyCreditPurchase] | Unset = UNSET
        if _purchases is not UNSET:
            purchases = []
            for purchases_item_data in _purchases:
                purchases_item = CompanyCreditPurchase.from_dict(purchases_item_data)

                purchases.append(purchases_item)

        _public_agents = d.pop("public_agents", UNSET)
        public_agents: list[CompanyCreditPublicAgent] | Unset = UNSET
        if _public_agents is not UNSET:
            public_agents = []
            for public_agents_item_data in _public_agents:
                public_agents_item = CompanyCreditPublicAgent.from_dict(public_agents_item_data)

                public_agents.append(public_agents_item)

        def _parse_payment_recovery_until(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                payment_recovery_until_type_0 = datetime.datetime.fromisoformat(data)

                return payment_recovery_until_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        payment_recovery_until = _parse_payment_recovery_until(
            d.pop("payment_recovery_until", UNSET)
        )

        company_billing_overview = cls(
            monthly_credits=monthly_credits,
            plan=plan,
            balance_microcredits=balance_microcredits,
            available_microcredits=available_microcredits,
            reserved_microcredits=reserved_microcredits,
            period_used_microcredits=period_used_microcredits,
            period_start=period_start,
            period_end=period_end,
            cancel_at_period_end=cancel_at_period_end,
            can_manage=can_manage,
            payments_available=payments_available,
            settings=settings,
            grants=grants,
            categories=categories,
            days=days,
            receipts=receipts,
            leads=leads,
            scheduled_monthly_credits=scheduled_monthly_credits,
            plan_change=plan_change,
            payment_attention=payment_attention,
            payment_liability_microcredits=payment_liability_microcredits,
            storage=storage,
            purchases=purchases,
            public_agents=public_agents,
            payment_recovery_until=payment_recovery_until,
        )

        return company_billing_overview
