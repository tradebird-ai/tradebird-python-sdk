from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.insight_range_object import InsightRangeObject
from ..models.insight_range_preset import InsightRangePreset

T = TypeVar("T", bound="InsightRange")


@_attrs_define
class InsightRange:
    """
    Attributes:
        object_ (InsightRangeObject):
        preset (InsightRangePreset):
        start_date (str): Inclusive UTC calendar date in YYYY-MM-DD form.
        end_date (str): Inclusive UTC calendar date in YYYY-MM-DD form.
    """

    object_: InsightRangeObject
    preset: InsightRangePreset
    start_date: str
    end_date: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        preset = self.preset.value

        start_date = self.start_date

        end_date = self.end_date

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "preset": preset,
                "start_date": start_date,
                "end_date": end_date,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = InsightRangeObject(d.pop("object"))

        preset = InsightRangePreset(d.pop("preset"))

        start_date = d.pop("start_date")

        end_date = d.pop("end_date")

        insight_range = cls(
            object_=object_,
            preset=preset,
            start_date=start_date,
            end_date=end_date,
        )

        insight_range.additional_properties = d
        return insight_range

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
