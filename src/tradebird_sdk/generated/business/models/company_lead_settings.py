from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="CompanyLeadSettings")


@_attrs_define
class CompanyLeadSettings:
    """
    Attributes:
        enabled (bool): Explicit human consent to automatically release waiting and new qualified leads within the
            budget and collect outstanding fees.
        budget_eur_cents (int):
        expected_revision (int):
    """

    enabled: bool
    budget_eur_cents: int
    expected_revision: int

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        budget_eur_cents = self.budget_eur_cents

        expected_revision = self.expected_revision

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "enabled": enabled,
                "budget_eur_cents": budget_eur_cents,
                "expected_revision": expected_revision,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        enabled = d.pop("enabled")

        budget_eur_cents = d.pop("budget_eur_cents")

        expected_revision = d.pop("expected_revision")

        company_lead_settings = cls(
            enabled=enabled,
            budget_eur_cents=budget_eur_cents,
            expected_revision=expected_revision,
        )

        return company_lead_settings
