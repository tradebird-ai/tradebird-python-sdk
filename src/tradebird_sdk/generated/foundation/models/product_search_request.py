from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.product_search_cache_mode import ProductSearchCacheMode
from ..models.product_search_condition import ProductSearchCondition
from ..models.product_search_sort import ProductSearchSort
from ..types import UNSET, Unset

T = TypeVar("T", bound="ProductSearchRequest")


@_attrs_define
class ProductSearchRequest:
    """
    Attributes:
        query (str): Product shopping query.
        country_code (str | Unset): ISO country code used for Google Shopping localization, for example DK.
        language (str | Unset): Interface/result language, for example da or en.
        location (str | Unset): Optional canonical Google location, for example Copenhagen, Denmark.
        currency (str | Unset): Preferred display currency for normalized prices.
        price_min (float | Unset):
        price_max (float | Unset):
        condition (ProductSearchCondition | Unset):
        sort (ProductSearchSort | Unset):
        limit (int | Unset):  Default: 8.
        include_offers (bool | Unset): Whether to enrich top products with merchant offers when needed. Default: True.
        cache_mode (ProductSearchCacheMode | Unset):
        max_age_seconds (int | Unset): Maximum acceptable cache age for default cache mode.
        include_stale_on_error (bool | Unset):  Default: True.
    """

    query: str
    country_code: str | Unset = UNSET
    language: str | Unset = UNSET
    location: str | Unset = UNSET
    currency: str | Unset = UNSET
    price_min: float | Unset = UNSET
    price_max: float | Unset = UNSET
    condition: ProductSearchCondition | Unset = UNSET
    sort: ProductSearchSort | Unset = UNSET
    limit: int | Unset = 8
    include_offers: bool | Unset = True
    cache_mode: ProductSearchCacheMode | Unset = UNSET
    max_age_seconds: int | Unset = UNSET
    include_stale_on_error: bool | Unset = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        query = self.query

        country_code = self.country_code

        language = self.language

        location = self.location

        currency = self.currency

        price_min = self.price_min

        price_max = self.price_max

        condition: str | Unset = UNSET
        if not isinstance(self.condition, Unset):
            condition = self.condition.value

        sort: str | Unset = UNSET
        if not isinstance(self.sort, Unset):
            sort = self.sort.value

        limit = self.limit

        include_offers = self.include_offers

        cache_mode: str | Unset = UNSET
        if not isinstance(self.cache_mode, Unset):
            cache_mode = self.cache_mode.value

        max_age_seconds = self.max_age_seconds

        include_stale_on_error = self.include_stale_on_error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "query": query,
            }
        )
        if country_code is not UNSET:
            field_dict["country_code"] = country_code
        if language is not UNSET:
            field_dict["language"] = language
        if location is not UNSET:
            field_dict["location"] = location
        if currency is not UNSET:
            field_dict["currency"] = currency
        if price_min is not UNSET:
            field_dict["price_min"] = price_min
        if price_max is not UNSET:
            field_dict["price_max"] = price_max
        if condition is not UNSET:
            field_dict["condition"] = condition
        if sort is not UNSET:
            field_dict["sort"] = sort
        if limit is not UNSET:
            field_dict["limit"] = limit
        if include_offers is not UNSET:
            field_dict["include_offers"] = include_offers
        if cache_mode is not UNSET:
            field_dict["cache_mode"] = cache_mode
        if max_age_seconds is not UNSET:
            field_dict["max_age_seconds"] = max_age_seconds
        if include_stale_on_error is not UNSET:
            field_dict["include_stale_on_error"] = include_stale_on_error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        query = d.pop("query")

        country_code = d.pop("country_code", UNSET)

        language = d.pop("language", UNSET)

        location = d.pop("location", UNSET)

        currency = d.pop("currency", UNSET)

        price_min = d.pop("price_min", UNSET)

        price_max = d.pop("price_max", UNSET)

        _condition = d.pop("condition", UNSET)
        condition: ProductSearchCondition | Unset
        if isinstance(_condition, Unset):
            condition = UNSET
        else:
            condition = ProductSearchCondition(_condition)

        _sort = d.pop("sort", UNSET)
        sort: ProductSearchSort | Unset
        if isinstance(_sort, Unset):
            sort = UNSET
        else:
            sort = ProductSearchSort(_sort)

        limit = d.pop("limit", UNSET)

        include_offers = d.pop("include_offers", UNSET)

        _cache_mode = d.pop("cache_mode", UNSET)
        cache_mode: ProductSearchCacheMode | Unset
        if isinstance(_cache_mode, Unset):
            cache_mode = UNSET
        else:
            cache_mode = ProductSearchCacheMode(_cache_mode)

        max_age_seconds = d.pop("max_age_seconds", UNSET)

        include_stale_on_error = d.pop("include_stale_on_error", UNSET)

        product_search_request = cls(
            query=query,
            country_code=country_code,
            language=language,
            location=location,
            currency=currency,
            price_min=price_min,
            price_max=price_max,
            condition=condition,
            sort=sort,
            limit=limit,
            include_offers=include_offers,
            cache_mode=cache_mode,
            max_age_seconds=max_age_seconds,
            include_stale_on_error=include_stale_on_error,
        )

        product_search_request.additional_properties = d
        return product_search_request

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
