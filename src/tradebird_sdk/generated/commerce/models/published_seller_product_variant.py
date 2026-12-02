from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.published_seller_commercial import PublishedSellerCommercial
    from ..models.published_seller_identifier import PublishedSellerIdentifier
    from ..models.published_seller_product_variant_attributes import (
        PublishedSellerProductVariantAttributes,
    )
    from ..models.published_seller_variant_option import PublishedSellerVariantOption


T = TypeVar("T", bound="PublishedSellerProductVariant")


@_attrs_define
class PublishedSellerProductVariant:
    """
    Attributes:
        id (UUID):
        product_id (UUID):
        name (str):
        commercial (PublishedSellerCommercial):
        sku (str | Unset):
        summary (str | Unset):
        attributes (PublishedSellerProductVariantAttributes | Unset):
        option_values (list[PublishedSellerVariantOption] | Unset):
        identifiers (list[PublishedSellerIdentifier] | Unset):
        lead_time_days (int | Unset):
        sort_order (int | Unset):
    """

    id: UUID
    product_id: UUID
    name: str
    commercial: PublishedSellerCommercial
    sku: str | Unset = UNSET
    summary: str | Unset = UNSET
    attributes: PublishedSellerProductVariantAttributes | Unset = UNSET
    option_values: list[PublishedSellerVariantOption] | Unset = UNSET
    identifiers: list[PublishedSellerIdentifier] | Unset = UNSET
    lead_time_days: int | Unset = UNSET
    sort_order: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        product_id = str(self.product_id)

        name = self.name

        commercial = self.commercial.to_dict()

        sku = self.sku

        summary = self.summary

        attributes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attributes, Unset):
            attributes = self.attributes.to_dict()

        option_values: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.option_values, Unset):
            option_values = []
            for option_values_item_data in self.option_values:
                option_values_item = option_values_item_data.to_dict()
                option_values.append(option_values_item)

        identifiers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.identifiers, Unset):
            identifiers = []
            for identifiers_item_data in self.identifiers:
                identifiers_item = identifiers_item_data.to_dict()
                identifiers.append(identifiers_item)

        lead_time_days = self.lead_time_days

        sort_order = self.sort_order

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "product_id": product_id,
                "name": name,
                "commercial": commercial,
            }
        )
        if sku is not UNSET:
            field_dict["sku"] = sku
        if summary is not UNSET:
            field_dict["summary"] = summary
        if attributes is not UNSET:
            field_dict["attributes"] = attributes
        if option_values is not UNSET:
            field_dict["option_values"] = option_values
        if identifiers is not UNSET:
            field_dict["identifiers"] = identifiers
        if lead_time_days is not UNSET:
            field_dict["lead_time_days"] = lead_time_days
        if sort_order is not UNSET:
            field_dict["sort_order"] = sort_order

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.published_seller_commercial import PublishedSellerCommercial  # noqa: PLC0415
        from ..models.published_seller_identifier import PublishedSellerIdentifier  # noqa: PLC0415
        from ..models.published_seller_product_variant_attributes import (
            PublishedSellerProductVariantAttributes,  # noqa: PLC0415
        )
        from ..models.published_seller_variant_option import (
            PublishedSellerVariantOption,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        product_id = UUID(d.pop("product_id"))

        name = d.pop("name")

        commercial = PublishedSellerCommercial.from_dict(d.pop("commercial"))

        sku = d.pop("sku", UNSET)

        summary = d.pop("summary", UNSET)

        _attributes = d.pop("attributes", UNSET)
        attributes: PublishedSellerProductVariantAttributes | Unset
        if isinstance(_attributes, Unset):
            attributes = UNSET
        else:
            attributes = PublishedSellerProductVariantAttributes.from_dict(_attributes)

        _option_values = d.pop("option_values", UNSET)
        option_values: list[PublishedSellerVariantOption] | Unset = UNSET
        if _option_values is not UNSET:
            option_values = []
            for option_values_item_data in _option_values:
                option_values_item = PublishedSellerVariantOption.from_dict(option_values_item_data)

                option_values.append(option_values_item)

        _identifiers = d.pop("identifiers", UNSET)
        identifiers: list[PublishedSellerIdentifier] | Unset = UNSET
        if _identifiers is not UNSET:
            identifiers = []
            for identifiers_item_data in _identifiers:
                identifiers_item = PublishedSellerIdentifier.from_dict(identifiers_item_data)

                identifiers.append(identifiers_item)

        lead_time_days = d.pop("lead_time_days", UNSET)

        sort_order = d.pop("sort_order", UNSET)

        published_seller_product_variant = cls(
            id=id,
            product_id=product_id,
            name=name,
            commercial=commercial,
            sku=sku,
            summary=summary,
            attributes=attributes,
            option_values=option_values,
            identifiers=identifiers,
            lead_time_days=lead_time_days,
            sort_order=sort_order,
        )

        published_seller_product_variant.additional_properties = d
        return published_seller_product_variant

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
