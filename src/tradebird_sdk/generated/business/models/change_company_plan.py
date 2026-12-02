from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.change_company_plan_monthly_credits import ChangeCompanyPlanMonthlyCredits

T = TypeVar("T", bound="ChangeCompanyPlan")


@_attrs_define
class ChangeCompanyPlan:
    """
    Attributes:
        id (UUID):
        expected_charge_eur_cents (int): Exact net upgrade charge displayed and approved by the caller. Zero for a
            downgrade or cancellation of a pending change.
        monthly_credits (ChangeCompanyPlanMonthlyCredits):
    """

    id: UUID
    expected_charge_eur_cents: int
    monthly_credits: ChangeCompanyPlanMonthlyCredits

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        expected_charge_eur_cents = self.expected_charge_eur_cents

        monthly_credits = self.monthly_credits.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "expected_charge_eur_cents": expected_charge_eur_cents,
                "monthly_credits": monthly_credits,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        expected_charge_eur_cents = d.pop("expected_charge_eur_cents")

        monthly_credits = ChangeCompanyPlanMonthlyCredits(d.pop("monthly_credits"))

        change_company_plan = cls(
            id=id,
            expected_charge_eur_cents=expected_charge_eur_cents,
            monthly_credits=monthly_credits,
        )

        return change_company_plan
