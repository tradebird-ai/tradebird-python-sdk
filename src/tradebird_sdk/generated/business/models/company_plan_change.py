from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.company_plan_change_monthly_credits import CompanyPlanChangeMonthlyCredits
from ..models.company_plan_change_state import CompanyPlanChangeState

T = TypeVar("T", bound="CompanyPlanChange")


@_attrs_define
class CompanyPlanChange:
    """
    Attributes:
        id (UUID):
        monthly_credits (CompanyPlanChangeMonthlyCredits):
        charge_eur_cents (int):
        state (CompanyPlanChangeState):
        checkout_url (str):
        effective_at (datetime.datetime):
    """

    id: UUID
    monthly_credits: CompanyPlanChangeMonthlyCredits
    charge_eur_cents: int
    state: CompanyPlanChangeState
    checkout_url: str
    effective_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        monthly_credits = self.monthly_credits.value

        charge_eur_cents = self.charge_eur_cents

        state = self.state.value

        checkout_url = self.checkout_url

        effective_at = self.effective_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "monthly_credits": monthly_credits,
                "charge_eur_cents": charge_eur_cents,
                "state": state,
                "checkout_url": checkout_url,
                "effective_at": effective_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        monthly_credits = CompanyPlanChangeMonthlyCredits(d.pop("monthly_credits"))

        charge_eur_cents = d.pop("charge_eur_cents")

        state = CompanyPlanChangeState(d.pop("state"))

        checkout_url = d.pop("checkout_url")

        effective_at = datetime.datetime.fromisoformat(d.pop("effective_at"))

        company_plan_change = cls(
            id=id,
            monthly_credits=monthly_credits,
            charge_eur_cents=charge_eur_cents,
            state=state,
            checkout_url=checkout_url,
            effective_at=effective_at,
        )

        return company_plan_change
