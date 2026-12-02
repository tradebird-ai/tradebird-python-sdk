from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PublishedSellerProductGroup")


@_attrs_define
class PublishedSellerProductGroup:
    """
    Attributes:
        id (UUID):
        name (str):
        summary (str | Unset):
        description (str | Unset):
        slug (str | Unset):
        category (str | Unset):
        marketplace_concept_id (UUID | Unset):
        external_url (str | Unset):
        source_kind (str | Unset):
        source_url (str | Unset):
        sort_order (int | Unset):
    """

    id: UUID
    name: str
    summary: str | Unset = UNSET
    description: str | Unset = UNSET
    slug: str | Unset = UNSET
    category: str | Unset = UNSET
    marketplace_concept_id: UUID | Unset = UNSET
    external_url: str | Unset = UNSET
    source_kind: str | Unset = UNSET
    source_url: str | Unset = UNSET
    sort_order: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        summary = self.summary

        description = self.description

        slug = self.slug

        category = self.category

        marketplace_concept_id: str | Unset = UNSET
        if not isinstance(self.marketplace_concept_id, Unset):
            marketplace_concept_id = str(self.marketplace_concept_id)

        external_url = self.external_url

        source_kind = self.source_kind

        source_url = self.source_url

        sort_order = self.sort_order

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
            }
        )
        if summary is not UNSET:
            field_dict["summary"] = summary
        if description is not UNSET:
            field_dict["description"] = description
        if slug is not UNSET:
            field_dict["slug"] = slug
        if category is not UNSET:
            field_dict["category"] = category
        if marketplace_concept_id is not UNSET:
            field_dict["marketplace_concept_id"] = marketplace_concept_id
        if external_url is not UNSET:
            field_dict["external_url"] = external_url
        if source_kind is not UNSET:
            field_dict["source_kind"] = source_kind
        if source_url is not UNSET:
            field_dict["source_url"] = source_url
        if sort_order is not UNSET:
            field_dict["sort_order"] = sort_order

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        summary = d.pop("summary", UNSET)

        description = d.pop("description", UNSET)

        slug = d.pop("slug", UNSET)

        category = d.pop("category", UNSET)

        _marketplace_concept_id = d.pop("marketplace_concept_id", UNSET)
        marketplace_concept_id: UUID | Unset
        if isinstance(_marketplace_concept_id, Unset):
            marketplace_concept_id = UNSET
        else:
            marketplace_concept_id = UUID(_marketplace_concept_id)

        external_url = d.pop("external_url", UNSET)

        source_kind = d.pop("source_kind", UNSET)

        source_url = d.pop("source_url", UNSET)

        sort_order = d.pop("sort_order", UNSET)

        published_seller_product_group = cls(
            id=id,
            name=name,
            summary=summary,
            description=description,
            slug=slug,
            category=category,
            marketplace_concept_id=marketplace_concept_id,
            external_url=external_url,
            source_kind=source_kind,
            source_url=source_url,
            sort_order=sort_order,
        )

        published_seller_product_group.additional_properties = d
        return published_seller_product_group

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
