from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.supplier_website_check import SupplierWebsiteCheck
    from ..models.supplier_website_daily_activity import SupplierWebsiteDailyActivity
    from ..models.supplier_website_inquiry_count import SupplierWebsiteInquiryCount
    from ..models.supplier_website_observation import SupplierWebsiteObservation


T = TypeVar("T", bound="SupplierWebsiteReport")


@_attrs_define
class SupplierWebsiteReport:
    """
    Attributes:
        days (int):
        daily (list[SupplierWebsiteDailyActivity]): UTC calendar-day totals, including quiet days. Information requests
            exclude known crawlers; inquiries count committed buyer conversations, not conversions.
        observations (list[SupplierWebsiteObservation]):
        inquiries (list[SupplierWebsiteInquiryCount]):
        checks (list[SupplierWebsiteCheck]):
    """

    days: int
    daily: list[SupplierWebsiteDailyActivity]
    observations: list[SupplierWebsiteObservation]
    inquiries: list[SupplierWebsiteInquiryCount]
    checks: list[SupplierWebsiteCheck]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        days = self.days

        daily = []
        for daily_item_data in self.daily:
            daily_item = daily_item_data.to_dict()
            daily.append(daily_item)

        observations = []
        for observations_item_data in self.observations:
            observations_item = observations_item_data.to_dict()
            observations.append(observations_item)

        inquiries = []
        for inquiries_item_data in self.inquiries:
            inquiries_item = inquiries_item_data.to_dict()
            inquiries.append(inquiries_item)

        checks = []
        for checks_item_data in self.checks:
            checks_item = checks_item_data.to_dict()
            checks.append(checks_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "days": days,
                "daily": daily,
                "observations": observations,
                "inquiries": inquiries,
                "checks": checks,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.supplier_website_check import SupplierWebsiteCheck  # noqa: PLC0415
        from ..models.supplier_website_daily_activity import (
            SupplierWebsiteDailyActivity,  # noqa: PLC0415
        )
        from ..models.supplier_website_inquiry_count import (
            SupplierWebsiteInquiryCount,  # noqa: PLC0415
        )
        from ..models.supplier_website_observation import (
            SupplierWebsiteObservation,  # noqa: PLC0415
        )

        d = dict(src_dict)
        days = d.pop("days")

        daily = []
        _daily = d.pop("daily")
        for daily_item_data in _daily:
            daily_item = SupplierWebsiteDailyActivity.from_dict(daily_item_data)

            daily.append(daily_item)

        observations = []
        _observations = d.pop("observations")
        for observations_item_data in _observations:
            observations_item = SupplierWebsiteObservation.from_dict(observations_item_data)

            observations.append(observations_item)

        inquiries = []
        _inquiries = d.pop("inquiries")
        for inquiries_item_data in _inquiries:
            inquiries_item = SupplierWebsiteInquiryCount.from_dict(inquiries_item_data)

            inquiries.append(inquiries_item)

        checks = []
        _checks = d.pop("checks")
        for checks_item_data in _checks:
            checks_item = SupplierWebsiteCheck.from_dict(checks_item_data)

            checks.append(checks_item)

        supplier_website_report = cls(
            days=days,
            daily=daily,
            observations=observations,
            inquiries=inquiries,
            checks=checks,
        )

        supplier_website_report.additional_properties = d
        return supplier_website_report

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
