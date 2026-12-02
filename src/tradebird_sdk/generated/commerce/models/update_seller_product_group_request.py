from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.seller_offering_source_kind import SellerOfferingSourceKind
from ..models.selling_product_status import SellingProductStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_seller_product_group_request_extensions import (
        UpdateSellerProductGroupRequestExtensions,
    )


T = TypeVar("T", bound="UpdateSellerProductGroupRequest")


@_attrs_define
class UpdateSellerProductGroupRequest:
    """
    Attributes:
        name (str | Unset):
        summary (str | Unset):
        description (str | Unset):
        slug (str | Unset):
        category (str | Unset):
        marketplace_concept_id (None | Unset | UUID):
        external_url (str | Unset):
        source_kind (SellerOfferingSourceKind | Unset):
        source_url (str | Unset):
        status (SellingProductStatus | Unset):
        sort_order (int | Unset):
        extensions (UpdateSellerProductGroupRequestExtensions | Unset):
    """

    name: str | Unset = UNSET
    summary: str | Unset = UNSET
    description: str | Unset = UNSET
    slug: str | Unset = UNSET
    category: str | Unset = UNSET
    marketplace_concept_id: None | Unset | UUID = UNSET
    external_url: str | Unset = UNSET
    source_kind: SellerOfferingSourceKind | Unset = UNSET
    source_url: str | Unset = UNSET
    status: SellingProductStatus | Unset = UNSET
    sort_order: int | Unset = UNSET
    extensions: UpdateSellerProductGroupRequestExtensions | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        summary = self.summary

        description = self.description

        slug = self.slug

        category = self.category

        marketplace_concept_id: None | str | Unset
        if isinstance(self.marketplace_concept_id, Unset):
            marketplace_concept_id = UNSET
        elif isinstance(self.marketplace_concept_id, UUID):
            marketplace_concept_id = str(self.marketplace_concept_id)
        else:
            marketplace_concept_id = self.marketplace_concept_id

        external_url = self.external_url

        source_kind: str | Unset = UNSET
        if not isinstance(self.source_kind, Unset):
            source_kind = self.source_kind.value

        source_url = self.source_url

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        sort_order = self.sort_order

        extensions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.extensions, Unset):
            extensions = self.extensions.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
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
        if status is not UNSET:
            field_dict["status"] = status
        if sort_order is not UNSET:
            field_dict["sort_order"] = sort_order
        if extensions is not UNSET:
            field_dict["extensions"] = extensions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_seller_product_group_request_extensions import (
            UpdateSellerProductGroupRequestExtensions,  # noqa: PLC0415
        )

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        summary = d.pop("summary", UNSET)

        description = d.pop("description", UNSET)

        slug = d.pop("slug", UNSET)

        category = d.pop("category", UNSET)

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

        external_url = d.pop("external_url", UNSET)

        _source_kind = d.pop("source_kind", UNSET)
        source_kind: SellerOfferingSourceKind | Unset
        if isinstance(_source_kind, Unset):
            source_kind = UNSET
        else:
            source_kind = SellerOfferingSourceKind(_source_kind)

        source_url = d.pop("source_url", UNSET)

        _status = d.pop("status", UNSET)
        status: SellingProductStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = SellingProductStatus(_status)

        sort_order = d.pop("sort_order", UNSET)

        _extensions = d.pop("extensions", UNSET)
        extensions: UpdateSellerProductGroupRequestExtensions | Unset
        if isinstance(_extensions, Unset):
            extensions = UNSET
        else:
            extensions = UpdateSellerProductGroupRequestExtensions.from_dict(_extensions)

        update_seller_product_group_request = cls(
            name=name,
            summary=summary,
            description=description,
            slug=slug,
            category=category,
            marketplace_concept_id=marketplace_concept_id,
            external_url=external_url,
            source_kind=source_kind,
            source_url=source_url,
            status=status,
            sort_order=sort_order,
            extensions=extensions,
        )

        update_seller_product_group_request.additional_properties = d
        return update_seller_product_group_request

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
