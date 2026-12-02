from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.published_seller_profile_target_type import PublishedSellerProfileTargetType
from ..types import UNSET, Unset

T = TypeVar("T", bound="PublishedSellerAttribute")


@_attrs_define
class PublishedSellerAttribute:
    """
    Attributes:
        id (UUID):
        target_type (PublishedSellerProfileTargetType):
        target_id (UUID):
        name (str):
        value (str):
        unit (str | Unset):
        source_kind (str | Unset):
        sort_order (int | Unset):
    """

    id: UUID
    target_type: PublishedSellerProfileTargetType
    target_id: UUID
    name: str
    value: str
    unit: str | Unset = UNSET
    source_kind: str | Unset = UNSET
    sort_order: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        target_type = self.target_type.value

        target_id = str(self.target_id)

        name = self.name

        value = self.value

        unit = self.unit

        source_kind = self.source_kind

        sort_order = self.sort_order

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "target_type": target_type,
                "target_id": target_id,
                "name": name,
                "value": value,
            }
        )
        if unit is not UNSET:
            field_dict["unit"] = unit
        if source_kind is not UNSET:
            field_dict["source_kind"] = source_kind
        if sort_order is not UNSET:
            field_dict["sort_order"] = sort_order

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        target_type = PublishedSellerProfileTargetType(d.pop("target_type"))

        target_id = UUID(d.pop("target_id"))

        name = d.pop("name")

        value = d.pop("value")

        unit = d.pop("unit", UNSET)

        source_kind = d.pop("source_kind", UNSET)

        sort_order = d.pop("sort_order", UNSET)

        published_seller_attribute = cls(
            id=id,
            target_type=target_type,
            target_id=target_id,
            name=name,
            value=value,
            unit=unit,
            source_kind=source_kind,
            sort_order=sort_order,
        )

        published_seller_attribute.additional_properties = d
        return published_seller_attribute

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
