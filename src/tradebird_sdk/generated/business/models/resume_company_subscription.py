from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.resume_company_subscription_monthly_credits import (
    ResumeCompanySubscriptionMonthlyCredits,
)

T = TypeVar("T", bound="ResumeCompanySubscription")


@_attrs_define
class ResumeCompanySubscription:
    """
    Attributes:
        monthly_credits (ResumeCompanySubscriptionMonthlyCredits): Explicitly approved monthly credits at the next
            renewal, including any scheduled downgrade. A stale tier is rejected. No charge or credit grant occurs today.
    """

    monthly_credits: ResumeCompanySubscriptionMonthlyCredits

    def to_dict(self) -> dict[str, Any]:
        monthly_credits = self.monthly_credits.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "monthly_credits": monthly_credits,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        monthly_credits = ResumeCompanySubscriptionMonthlyCredits(d.pop("monthly_credits"))

        resume_company_subscription = cls(
            monthly_credits=monthly_credits,
        )

        return resume_company_subscription
