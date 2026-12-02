from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.supplier_website_observation_traffic_class import (
    SupplierWebsiteObservationTrafficClass,
)
from ..models.supplier_website_source import SupplierWebsiteSource

T = TypeVar("T", bound="SupplierWebsiteObservation")


@_attrs_define
class SupplierWebsiteObservation:
    """
    Attributes:
        source (SupplierWebsiteSource): Unverified origin hint. Never identity or authority, and not proof of provider
            attribution.
        traffic_class (SupplierWebsiteObservationTrafficClass):
        count (int):
    """

    source: SupplierWebsiteSource
    traffic_class: SupplierWebsiteObservationTrafficClass
    count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source = self.source.value

        traffic_class = self.traffic_class.value

        count = self.count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "source": source,
                "traffic_class": traffic_class,
                "count": count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        source = SupplierWebsiteSource(d.pop("source"))

        traffic_class = SupplierWebsiteObservationTrafficClass(d.pop("traffic_class"))

        count = d.pop("count")

        supplier_website_observation = cls(
            source=source,
            traffic_class=traffic_class,
            count=count,
        )

        supplier_website_observation.additional_properties = d
        return supplier_website_observation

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
