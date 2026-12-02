from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.product_search_response_object import ProductSearchResponseObject
from ..models.product_search_response_provider import ProductSearchResponseProvider
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.product_search_cache_metadata import ProductSearchCacheMetadata
    from ..models.product_search_item import ProductSearchItem


T = TypeVar("T", bound="ProductSearchResponse")


@_attrs_define
class ProductSearchResponse:
    """
    Attributes:
        object_ (ProductSearchResponseObject):
        query (str):
        provider (ProductSearchResponseProvider):
        checked_at (datetime.datetime):
        data (list[ProductSearchItem]):
        cache (ProductSearchCacheMetadata):
        country_code (None | str | Unset):
        language (None | str | Unset):
        location (None | str | Unset):
        provider_request_count (int | Unset):
        direct_link_count (int | Unset):
    """

    object_: ProductSearchResponseObject
    query: str
    provider: ProductSearchResponseProvider
    checked_at: datetime.datetime
    data: list[ProductSearchItem]
    cache: ProductSearchCacheMetadata
    country_code: None | str | Unset = UNSET
    language: None | str | Unset = UNSET
    location: None | str | Unset = UNSET
    provider_request_count: int | Unset = UNSET
    direct_link_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        query = self.query

        provider = self.provider.value

        checked_at = self.checked_at.isoformat()

        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        cache = self.cache.to_dict()

        country_code: None | str | Unset
        if isinstance(self.country_code, Unset):
            country_code = UNSET
        else:
            country_code = self.country_code

        language: None | str | Unset
        if isinstance(self.language, Unset):
            language = UNSET
        else:
            language = self.language

        location: None | str | Unset
        if isinstance(self.location, Unset):
            location = UNSET
        else:
            location = self.location

        provider_request_count = self.provider_request_count

        direct_link_count = self.direct_link_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "query": query,
                "provider": provider,
                "checked_at": checked_at,
                "data": data,
                "cache": cache,
            }
        )
        if country_code is not UNSET:
            field_dict["country_code"] = country_code
        if language is not UNSET:
            field_dict["language"] = language
        if location is not UNSET:
            field_dict["location"] = location
        if provider_request_count is not UNSET:
            field_dict["provider_request_count"] = provider_request_count
        if direct_link_count is not UNSET:
            field_dict["direct_link_count"] = direct_link_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.product_search_cache_metadata import (
            ProductSearchCacheMetadata,  # noqa: PLC0415
        )
        from ..models.product_search_item import ProductSearchItem  # noqa: PLC0415

        d = dict(src_dict)
        object_ = ProductSearchResponseObject(d.pop("object"))

        query = d.pop("query")

        provider = ProductSearchResponseProvider(d.pop("provider"))

        checked_at = datetime.datetime.fromisoformat(d.pop("checked_at"))

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = ProductSearchItem.from_dict(data_item_data)

            data.append(data_item)

        cache = ProductSearchCacheMetadata.from_dict(d.pop("cache"))

        def _parse_country_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        country_code = _parse_country_code(d.pop("country_code", UNSET))

        def _parse_language(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        language = _parse_language(d.pop("language", UNSET))

        def _parse_location(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        location = _parse_location(d.pop("location", UNSET))

        provider_request_count = d.pop("provider_request_count", UNSET)

        direct_link_count = d.pop("direct_link_count", UNSET)

        product_search_response = cls(
            object_=object_,
            query=query,
            provider=provider,
            checked_at=checked_at,
            data=data,
            cache=cache,
            country_code=country_code,
            language=language,
            location=location,
            provider_request_count=provider_request_count,
            direct_link_count=direct_link_count,
        )

        product_search_response.additional_properties = d
        return product_search_response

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
