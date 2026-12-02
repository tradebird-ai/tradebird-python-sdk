from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.seller_offering_source_kind import SellerOfferingSourceKind
from ..models.seller_product_group_object import SellerProductGroupObject
from ..models.selling_product_status import SellingProductStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.seller_product_group_extensions import SellerProductGroupExtensions


T = TypeVar("T", bound="SellerProductGroup")


@_attrs_define
class SellerProductGroup:
    """
    Attributes:
        object_ (SellerProductGroupObject):
        id (UUID):
        name (str):
        summary (str):
        description (str):
        slug (str):
        category (str):
        external_url (str):
        source_kind (SellerOfferingSourceKind):
        source_url (str):
        status (SellingProductStatus):
        sort_order (int):
        extensions (SellerProductGroupExtensions):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        marketplace_concept_id (None | Unset | UUID):
    """

    object_: SellerProductGroupObject
    id: UUID
    name: str
    summary: str
    description: str
    slug: str
    category: str
    external_url: str
    source_kind: SellerOfferingSourceKind
    source_url: str
    status: SellingProductStatus
    sort_order: int
    extensions: SellerProductGroupExtensions
    created_at: datetime.datetime
    updated_at: datetime.datetime
    marketplace_concept_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        name = self.name

        summary = self.summary

        description = self.description

        slug = self.slug

        category = self.category

        external_url = self.external_url

        source_kind = self.source_kind.value

        source_url = self.source_url

        status = self.status.value

        sort_order = self.sort_order

        extensions = self.extensions.to_dict()

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        marketplace_concept_id: None | str | Unset
        if isinstance(self.marketplace_concept_id, Unset):
            marketplace_concept_id = UNSET
        elif isinstance(self.marketplace_concept_id, UUID):
            marketplace_concept_id = str(self.marketplace_concept_id)
        else:
            marketplace_concept_id = self.marketplace_concept_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "name": name,
                "summary": summary,
                "description": description,
                "slug": slug,
                "category": category,
                "external_url": external_url,
                "source_kind": source_kind,
                "source_url": source_url,
                "status": status,
                "sort_order": sort_order,
                "extensions": extensions,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if marketplace_concept_id is not UNSET:
            field_dict["marketplace_concept_id"] = marketplace_concept_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.seller_product_group_extensions import (
            SellerProductGroupExtensions,  # noqa: PLC0415
        )

        d = dict(src_dict)
        object_ = SellerProductGroupObject(d.pop("object"))

        id = UUID(d.pop("id"))

        name = d.pop("name")

        summary = d.pop("summary")

        description = d.pop("description")

        slug = d.pop("slug")

        category = d.pop("category")

        external_url = d.pop("external_url")

        source_kind = SellerOfferingSourceKind(d.pop("source_kind"))

        source_url = d.pop("source_url")

        status = SellingProductStatus(d.pop("status"))

        sort_order = d.pop("sort_order")

        extensions = SellerProductGroupExtensions.from_dict(d.pop("extensions"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_marketplace_concept_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                marketplace_concept_id_type_0 = UUID(data)

                return marketplace_concept_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        marketplace_concept_id = _parse_marketplace_concept_id(
            d.pop("marketplace_concept_id", UNSET)
        )

        seller_product_group = cls(
            object_=object_,
            id=id,
            name=name,
            summary=summary,
            description=description,
            slug=slug,
            category=category,
            external_url=external_url,
            source_kind=source_kind,
            source_url=source_url,
            status=status,
            sort_order=sort_order,
            extensions=extensions,
            created_at=created_at,
            updated_at=updated_at,
            marketplace_concept_id=marketplace_concept_id,
        )

        seller_product_group.additional_properties = d
        return seller_product_group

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
