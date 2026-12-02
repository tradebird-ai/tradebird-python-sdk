from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.seller_offering_source_kind import SellerOfferingSourceKind
from ..models.seller_price_visibility import SellerPriceVisibility
from ..models.seller_service_object import SellerServiceObject
from ..models.selling_product_status import SellingProductStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.seller_service_extensions import SellerServiceExtensions


T = TypeVar("T", bound="SellerService")


@_attrs_define
class SellerService:
    """
    Attributes:
        object_ (SellerServiceObject):
        id (UUID):
        name (str):
        slug (str):
        summary (str):
        description (str):
        category (str):
        industries (list[str]):
        service_area (str):
        lead_time_notes (str):
        pricing_notes (str):
        price_visibility (SellerPriceVisibility):
        currency_code (str):
        status (SellingProductStatus):
        external_url (str):
        source_kind (SellerOfferingSourceKind):
        source_url (str):
        extensions (SellerServiceExtensions):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        marketplace_concept_id (None | Unset | UUID):
        price_amount_minor (int | None | Unset):
        price_min_amount_minor (int | None | Unset):
        price_max_amount_minor (int | None | Unset):
        sold_quantity_value (float | None | Unset):
        sold_unit_code (None | str | Unset):
        price_base_quantity_value (float | None | Unset):
        price_base_unit_code (None | str | Unset):
        min_order_quantity_value (float | None | Unset):
        min_order_unit_code (None | str | Unset):
    """

    object_: SellerServiceObject
    id: UUID
    name: str
    slug: str
    summary: str
    description: str
    category: str
    industries: list[str]
    service_area: str
    lead_time_notes: str
    pricing_notes: str
    price_visibility: SellerPriceVisibility
    currency_code: str
    status: SellingProductStatus
    external_url: str
    source_kind: SellerOfferingSourceKind
    source_url: str
    extensions: SellerServiceExtensions
    created_at: datetime.datetime
    updated_at: datetime.datetime
    marketplace_concept_id: None | Unset | UUID = UNSET
    price_amount_minor: int | None | Unset = UNSET
    price_min_amount_minor: int | None | Unset = UNSET
    price_max_amount_minor: int | None | Unset = UNSET
    sold_quantity_value: float | None | Unset = UNSET
    sold_unit_code: None | str | Unset = UNSET
    price_base_quantity_value: float | None | Unset = UNSET
    price_base_unit_code: None | str | Unset = UNSET
    min_order_quantity_value: float | None | Unset = UNSET
    min_order_unit_code: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        name = self.name

        slug = self.slug

        summary = self.summary

        description = self.description

        category = self.category

        industries = self.industries

        service_area = self.service_area

        lead_time_notes = self.lead_time_notes

        pricing_notes = self.pricing_notes

        price_visibility = self.price_visibility.value

        currency_code = self.currency_code

        status = self.status.value

        external_url = self.external_url

        source_kind = self.source_kind.value

        source_url = self.source_url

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

        price_amount_minor: int | None | Unset
        if isinstance(self.price_amount_minor, Unset):
            price_amount_minor = UNSET
        else:
            price_amount_minor = self.price_amount_minor

        price_min_amount_minor: int | None | Unset
        if isinstance(self.price_min_amount_minor, Unset):
            price_min_amount_minor = UNSET
        else:
            price_min_amount_minor = self.price_min_amount_minor

        price_max_amount_minor: int | None | Unset
        if isinstance(self.price_max_amount_minor, Unset):
            price_max_amount_minor = UNSET
        else:
            price_max_amount_minor = self.price_max_amount_minor

        sold_quantity_value: float | None | Unset
        if isinstance(self.sold_quantity_value, Unset):
            sold_quantity_value = UNSET
        else:
            sold_quantity_value = self.sold_quantity_value

        sold_unit_code: None | str | Unset
        if isinstance(self.sold_unit_code, Unset):
            sold_unit_code = UNSET
        else:
            sold_unit_code = self.sold_unit_code

        price_base_quantity_value: float | None | Unset
        if isinstance(self.price_base_quantity_value, Unset):
            price_base_quantity_value = UNSET
        else:
            price_base_quantity_value = self.price_base_quantity_value

        price_base_unit_code: None | str | Unset
        if isinstance(self.price_base_unit_code, Unset):
            price_base_unit_code = UNSET
        else:
            price_base_unit_code = self.price_base_unit_code

        min_order_quantity_value: float | None | Unset
        if isinstance(self.min_order_quantity_value, Unset):
            min_order_quantity_value = UNSET
        else:
            min_order_quantity_value = self.min_order_quantity_value

        min_order_unit_code: None | str | Unset
        if isinstance(self.min_order_unit_code, Unset):
            min_order_unit_code = UNSET
        else:
            min_order_unit_code = self.min_order_unit_code

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "name": name,
                "slug": slug,
                "summary": summary,
                "description": description,
                "category": category,
                "industries": industries,
                "service_area": service_area,
                "lead_time_notes": lead_time_notes,
                "pricing_notes": pricing_notes,
                "price_visibility": price_visibility,
                "currency_code": currency_code,
                "status": status,
                "external_url": external_url,
                "source_kind": source_kind,
                "source_url": source_url,
                "extensions": extensions,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if marketplace_concept_id is not UNSET:
            field_dict["marketplace_concept_id"] = marketplace_concept_id
        if price_amount_minor is not UNSET:
            field_dict["price_amount_minor"] = price_amount_minor
        if price_min_amount_minor is not UNSET:
            field_dict["price_min_amount_minor"] = price_min_amount_minor
        if price_max_amount_minor is not UNSET:
            field_dict["price_max_amount_minor"] = price_max_amount_minor
        if sold_quantity_value is not UNSET:
            field_dict["sold_quantity_value"] = sold_quantity_value
        if sold_unit_code is not UNSET:
            field_dict["sold_unit_code"] = sold_unit_code
        if price_base_quantity_value is not UNSET:
            field_dict["price_base_quantity_value"] = price_base_quantity_value
        if price_base_unit_code is not UNSET:
            field_dict["price_base_unit_code"] = price_base_unit_code
        if min_order_quantity_value is not UNSET:
            field_dict["min_order_quantity_value"] = min_order_quantity_value
        if min_order_unit_code is not UNSET:
            field_dict["min_order_unit_code"] = min_order_unit_code

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.seller_service_extensions import SellerServiceExtensions  # noqa: PLC0415

        d = dict(src_dict)
        object_ = SellerServiceObject(d.pop("object"))

        id = UUID(d.pop("id"))

        name = d.pop("name")

        slug = d.pop("slug")

        summary = d.pop("summary")

        description = d.pop("description")

        category = d.pop("category")

        industries = cast(list[str], d.pop("industries"))

        service_area = d.pop("service_area")

        lead_time_notes = d.pop("lead_time_notes")

        pricing_notes = d.pop("pricing_notes")

        price_visibility = SellerPriceVisibility(d.pop("price_visibility"))

        currency_code = d.pop("currency_code")

        status = SellingProductStatus(d.pop("status"))

        external_url = d.pop("external_url")

        source_kind = SellerOfferingSourceKind(d.pop("source_kind"))

        source_url = d.pop("source_url")

        extensions = SellerServiceExtensions.from_dict(d.pop("extensions"))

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

        def _parse_price_amount_minor(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        price_amount_minor = _parse_price_amount_minor(d.pop("price_amount_minor", UNSET))

        def _parse_price_min_amount_minor(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        price_min_amount_minor = _parse_price_min_amount_minor(
            d.pop("price_min_amount_minor", UNSET)
        )

        def _parse_price_max_amount_minor(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        price_max_amount_minor = _parse_price_max_amount_minor(
            d.pop("price_max_amount_minor", UNSET)
        )

        def _parse_sold_quantity_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        sold_quantity_value = _parse_sold_quantity_value(d.pop("sold_quantity_value", UNSET))

        def _parse_sold_unit_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sold_unit_code = _parse_sold_unit_code(d.pop("sold_unit_code", UNSET))

        def _parse_price_base_quantity_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        price_base_quantity_value = _parse_price_base_quantity_value(
            d.pop("price_base_quantity_value", UNSET)
        )

        def _parse_price_base_unit_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        price_base_unit_code = _parse_price_base_unit_code(d.pop("price_base_unit_code", UNSET))

        def _parse_min_order_quantity_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        min_order_quantity_value = _parse_min_order_quantity_value(
            d.pop("min_order_quantity_value", UNSET)
        )

        def _parse_min_order_unit_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        min_order_unit_code = _parse_min_order_unit_code(d.pop("min_order_unit_code", UNSET))

        seller_service = cls(
            object_=object_,
            id=id,
            name=name,
            slug=slug,
            summary=summary,
            description=description,
            category=category,
            industries=industries,
            service_area=service_area,
            lead_time_notes=lead_time_notes,
            pricing_notes=pricing_notes,
            price_visibility=price_visibility,
            currency_code=currency_code,
            status=status,
            external_url=external_url,
            source_kind=source_kind,
            source_url=source_url,
            extensions=extensions,
            created_at=created_at,
            updated_at=updated_at,
            marketplace_concept_id=marketplace_concept_id,
            price_amount_minor=price_amount_minor,
            price_min_amount_minor=price_min_amount_minor,
            price_max_amount_minor=price_max_amount_minor,
            sold_quantity_value=sold_quantity_value,
            sold_unit_code=sold_unit_code,
            price_base_quantity_value=price_base_quantity_value,
            price_base_unit_code=price_base_unit_code,
            min_order_quantity_value=min_order_quantity_value,
            min_order_unit_code=min_order_unit_code,
        )

        seller_service.additional_properties = d
        return seller_service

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
