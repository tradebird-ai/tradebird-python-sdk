from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.published_seller_profile_target_type import PublishedSellerProfileTargetType
from ..types import UNSET, Unset

T = TypeVar("T", bound="PublishedSellerMediaLink")


@_attrs_define
class PublishedSellerMediaLink:
    """
    Attributes:
        id (UUID):
        media_id (UUID):
        target_type (PublishedSellerProfileTargetType):
        target_id (UUID):
        role (str):
        sort_order (int | Unset):
    """

    id: UUID
    media_id: UUID
    target_type: PublishedSellerProfileTargetType
    target_id: UUID
    role: str
    sort_order: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        media_id = str(self.media_id)

        target_type = self.target_type.value

        target_id = str(self.target_id)

        role = self.role

        sort_order = self.sort_order

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "media_id": media_id,
                "target_type": target_type,
                "target_id": target_id,
                "role": role,
            }
        )
        if sort_order is not UNSET:
            field_dict["sort_order"] = sort_order

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        media_id = UUID(d.pop("media_id"))

        target_type = PublishedSellerProfileTargetType(d.pop("target_type"))

        target_id = UUID(d.pop("target_id"))

        role = d.pop("role")

        sort_order = d.pop("sort_order", UNSET)

        published_seller_media_link = cls(
            id=id,
            media_id=media_id,
            target_type=target_type,
            target_id=target_id,
            role=role,
            sort_order=sort_order,
        )

        published_seller_media_link.additional_properties = d
        return published_seller_media_link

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
