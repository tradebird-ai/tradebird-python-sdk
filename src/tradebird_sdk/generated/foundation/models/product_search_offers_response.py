from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.product_search_offers_response_object import ProductSearchOffersResponseObject
from ..models.product_search_offers_response_provider import ProductSearchOffersResponseProvider
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.product_search_offer import ProductSearchOffer


T = TypeVar("T", bound="ProductSearchOffersResponse")


@_attrs_define
class ProductSearchOffersResponse:
    """
    Attributes:
        object_ (ProductSearchOffersResponseObject):
        provider (ProductSearchOffersResponseProvider):
        checked_at (datetime.datetime):
        offers (list[ProductSearchOffer]):
        offers_count (int | None | Unset):
        provider_request_count (int | None | Unset):
    """

    object_: ProductSearchOffersResponseObject
    provider: ProductSearchOffersResponseProvider
    checked_at: datetime.datetime
    offers: list[ProductSearchOffer]
    offers_count: int | None | Unset = UNSET
    provider_request_count: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        provider = self.provider.value

        checked_at = self.checked_at.isoformat()

        offers = []
        for offers_item_data in self.offers:
            offers_item = offers_item_data.to_dict()
            offers.append(offers_item)

        offers_count: int | None | Unset
        if isinstance(self.offers_count, Unset):
            offers_count = UNSET
        else:
            offers_count = self.offers_count

        provider_request_count: int | None | Unset
        if isinstance(self.provider_request_count, Unset):
            provider_request_count = UNSET
        else:
            provider_request_count = self.provider_request_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "provider": provider,
                "checked_at": checked_at,
                "offers": offers,
            }
        )
        if offers_count is not UNSET:
            field_dict["offers_count"] = offers_count
        if provider_request_count is not UNSET:
            field_dict["provider_request_count"] = provider_request_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.product_search_offer import ProductSearchOffer  # noqa: PLC0415

        d = dict(src_dict)
        object_ = ProductSearchOffersResponseObject(d.pop("object"))

        provider = ProductSearchOffersResponseProvider(d.pop("provider"))

        checked_at = datetime.datetime.fromisoformat(d.pop("checked_at"))

        offers = []
        _offers = d.pop("offers")
        for offers_item_data in _offers:
            offers_item = ProductSearchOffer.from_dict(offers_item_data)

            offers.append(offers_item)

        def _parse_offers_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        offers_count = _parse_offers_count(d.pop("offers_count", UNSET))

        def _parse_provider_request_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        provider_request_count = _parse_provider_request_count(
            d.pop("provider_request_count", UNSET)
        )

        product_search_offers_response = cls(
            object_=object_,
            provider=provider,
            checked_at=checked_at,
            offers=offers,
            offers_count=offers_count,
            provider_request_count=provider_request_count,
        )

        product_search_offers_response.additional_properties = d
        return product_search_offers_response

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
