from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.seller_attribute_value_object import SellerAttributeValueObject
from ..models.seller_attribute_value_source_kind import SellerAttributeValueSourceKind
from ..models.seller_attribute_value_target_type import SellerAttributeValueTargetType

if TYPE_CHECKING:
    from ..models.seller_attribute_value_extensions import SellerAttributeValueExtensions


T = TypeVar("T", bound="SellerAttributeValue")


@_attrs_define
class SellerAttributeValue:
    """
    Attributes:
        object_ (SellerAttributeValueObject):
        id (UUID):
        target_type (SellerAttributeValueTargetType):
        target_id (UUID):
        name (str):
        value (str):
        unit (str):
        source_kind (SellerAttributeValueSourceKind):
        sort_order (int):
        extensions (SellerAttributeValueExtensions):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
    """

    object_: SellerAttributeValueObject
    id: UUID
    target_type: SellerAttributeValueTargetType
    target_id: UUID
    name: str
    value: str
    unit: str
    source_kind: SellerAttributeValueSourceKind
    sort_order: int
    extensions: SellerAttributeValueExtensions
    created_at: datetime.datetime
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        target_type = self.target_type.value

        target_id = str(self.target_id)

        name = self.name

        value = self.value

        unit = self.unit

        source_kind = self.source_kind.value

        sort_order = self.sort_order

        extensions = self.extensions.to_dict()

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "target_type": target_type,
                "target_id": target_id,
                "name": name,
                "value": value,
                "unit": unit,
                "source_kind": source_kind,
                "sort_order": sort_order,
                "extensions": extensions,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.seller_attribute_value_extensions import (
            SellerAttributeValueExtensions,  # noqa: PLC0415
        )

        d = dict(src_dict)
        object_ = SellerAttributeValueObject(d.pop("object"))

        id = UUID(d.pop("id"))

        target_type = SellerAttributeValueTargetType(d.pop("target_type"))

        target_id = UUID(d.pop("target_id"))

        name = d.pop("name")

        value = d.pop("value")

        unit = d.pop("unit")

        source_kind = SellerAttributeValueSourceKind(d.pop("source_kind"))

        sort_order = d.pop("sort_order")

        extensions = SellerAttributeValueExtensions.from_dict(d.pop("extensions"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        seller_attribute_value = cls(
            object_=object_,
            id=id,
            target_type=target_type,
            target_id=target_id,
            name=name,
            value=value,
            unit=unit,
            source_kind=source_kind,
            sort_order=sort_order,
            extensions=extensions,
            created_at=created_at,
            updated_at=updated_at,
        )

        seller_attribute_value.additional_properties = d
        return seller_attribute_value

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
