from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.seller_media_link_object import SellerMediaLinkObject
from ..models.seller_media_role import SellerMediaRole
from ..models.seller_profile_target_type import SellerProfileTargetType

T = TypeVar("T", bound="SellerMediaLink")


@_attrs_define
class SellerMediaLink:
    """
    Attributes:
        object_ (SellerMediaLinkObject):
        id (UUID):
        media_id (UUID):
        target_type (SellerProfileTargetType):
        target_id (UUID):
        role (SellerMediaRole):
        sort_order (int):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
    """

    object_: SellerMediaLinkObject
    id: UUID
    media_id: UUID
    target_type: SellerProfileTargetType
    target_id: UUID
    role: SellerMediaRole
    sort_order: int
    created_at: datetime.datetime
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        media_id = str(self.media_id)

        target_type = self.target_type.value

        target_id = str(self.target_id)

        role = self.role.value

        sort_order = self.sort_order

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "media_id": media_id,
                "target_type": target_type,
                "target_id": target_id,
                "role": role,
                "sort_order": sort_order,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = SellerMediaLinkObject(d.pop("object"))

        id = UUID(d.pop("id"))

        media_id = UUID(d.pop("media_id"))

        target_type = SellerProfileTargetType(d.pop("target_type"))

        target_id = UUID(d.pop("target_id"))

        role = SellerMediaRole(d.pop("role"))

        sort_order = d.pop("sort_order")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        seller_media_link = cls(
            object_=object_,
            id=id,
            media_id=media_id,
            target_type=target_type,
            target_id=target_id,
            role=role,
            sort_order=sort_order,
            created_at=created_at,
            updated_at=updated_at,
        )

        seller_media_link.additional_properties = d
        return seller_media_link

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
