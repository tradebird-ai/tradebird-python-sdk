from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.seller_media_role import SellerMediaRole
from ..models.seller_profile_target_type import SellerProfileTargetType
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateSellerMediaLinkRequest")


@_attrs_define
class CreateSellerMediaLinkRequest:
    """
    Attributes:
        media_id (UUID):
        target_type (SellerProfileTargetType):
        target_id (UUID):
        role (SellerMediaRole):
        sort_order (int | Unset):
    """

    media_id: UUID
    target_type: SellerProfileTargetType
    target_id: UUID
    role: SellerMediaRole
    sort_order: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        media_id = str(self.media_id)

        target_type = self.target_type.value

        target_id = str(self.target_id)

        role = self.role.value

        sort_order = self.sort_order

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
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
        media_id = UUID(d.pop("media_id"))

        target_type = SellerProfileTargetType(d.pop("target_type"))

        target_id = UUID(d.pop("target_id"))

        role = SellerMediaRole(d.pop("role"))

        sort_order = d.pop("sort_order", UNSET)

        create_seller_media_link_request = cls(
            media_id=media_id,
            target_type=target_type,
            target_id=target_id,
            role=role,
            sort_order=sort_order,
        )

        create_seller_media_link_request.additional_properties = d
        return create_seller_media_link_request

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
