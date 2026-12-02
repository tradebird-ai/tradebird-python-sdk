from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.published_seller_proof_kind import PublishedSellerProofKind
from ..models.published_seller_proof_related_target_type import (
    PublishedSellerProofRelatedTargetType,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PublishedSellerProof")


@_attrs_define
class PublishedSellerProof:
    """
    Attributes:
        id (UUID):
        kind (PublishedSellerProofKind):
        title (str):
        summary (str):
        media_ids (list[UUID]):
        customer_name (str | Unset):
        public_url (str | Unset):
        related_target_type (PublishedSellerProofRelatedTargetType | Unset):
        related_target_id (UUID | Unset):
    """

    id: UUID
    kind: PublishedSellerProofKind
    title: str
    summary: str
    media_ids: list[UUID]
    customer_name: str | Unset = UNSET
    public_url: str | Unset = UNSET
    related_target_type: PublishedSellerProofRelatedTargetType | Unset = UNSET
    related_target_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        kind = self.kind.value

        title = self.title

        summary = self.summary

        media_ids = []
        for media_ids_item_data in self.media_ids:
            media_ids_item = str(media_ids_item_data)
            media_ids.append(media_ids_item)

        customer_name = self.customer_name

        public_url = self.public_url

        related_target_type: str | Unset = UNSET
        if not isinstance(self.related_target_type, Unset):
            related_target_type = self.related_target_type.value

        related_target_id: str | Unset = UNSET
        if not isinstance(self.related_target_id, Unset):
            related_target_id = str(self.related_target_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "title": title,
                "summary": summary,
                "media_ids": media_ids,
            }
        )
        if customer_name is not UNSET:
            field_dict["customer_name"] = customer_name
        if public_url is not UNSET:
            field_dict["public_url"] = public_url
        if related_target_type is not UNSET:
            field_dict["related_target_type"] = related_target_type
        if related_target_id is not UNSET:
            field_dict["related_target_id"] = related_target_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        kind = PublishedSellerProofKind(d.pop("kind"))

        title = d.pop("title")

        summary = d.pop("summary")

        media_ids = []
        _media_ids = d.pop("media_ids")
        for media_ids_item_data in _media_ids:
            media_ids_item = UUID(media_ids_item_data)

            media_ids.append(media_ids_item)

        customer_name = d.pop("customer_name", UNSET)

        public_url = d.pop("public_url", UNSET)

        _related_target_type = d.pop("related_target_type", UNSET)
        related_target_type: PublishedSellerProofRelatedTargetType | Unset
        if isinstance(_related_target_type, Unset):
            related_target_type = UNSET
        else:
            related_target_type = PublishedSellerProofRelatedTargetType(_related_target_type)

        _related_target_id = d.pop("related_target_id", UNSET)
        related_target_id: UUID | Unset
        if isinstance(_related_target_id, Unset):
            related_target_id = UNSET
        else:
            related_target_id = UUID(_related_target_id)

        published_seller_proof = cls(
            id=id,
            kind=kind,
            title=title,
            summary=summary,
            media_ids=media_ids,
            customer_name=customer_name,
            public_url=public_url,
            related_target_type=related_target_type,
            related_target_id=related_target_id,
        )

        published_seller_proof.additional_properties = d
        return published_seller_proof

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
