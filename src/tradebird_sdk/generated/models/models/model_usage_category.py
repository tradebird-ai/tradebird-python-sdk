from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.model_usage_category_category import ModelUsageCategoryCategory

T = TypeVar("T", bound="ModelUsageCategory")


@_attrs_define
class ModelUsageCategory:
    """
    Attributes:
        category (ModelUsageCategoryCategory):
        used_usd_micros (int):
    """

    category: ModelUsageCategoryCategory
    used_usd_micros: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        category = self.category.value

        used_usd_micros = self.used_usd_micros

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "category": category,
                "used_usd_micros": used_usd_micros,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        category = ModelUsageCategoryCategory(d.pop("category"))

        used_usd_micros = d.pop("used_usd_micros")

        model_usage_category = cls(
            category=category,
            used_usd_micros=used_usd_micros,
        )

        model_usage_category.additional_properties = d
        return model_usage_category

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
