from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.product_search_link_kind import ProductSearchLinkKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.product_search_money import ProductSearchMoney


T = TypeVar("T", bound="ProductSearchOffer")


@_attrs_define
class ProductSearchOffer:
    """
    Attributes:
        title (str):
        seller (str):
        merchant_domain (None | str | Unset):
        buy_url (None | str | Unset):
        buy_url_kind (ProductSearchLinkKind | Unset):
        price (ProductSearchMoney | Unset):
        delivery (None | str | Unset):
        total_price (ProductSearchMoney | Unset):
        rating (float | None | Unset):
        reviews (int | None | Unset):
        details (list[str] | Unset):
    """

    title: str
    seller: str
    merchant_domain: None | str | Unset = UNSET
    buy_url: None | str | Unset = UNSET
    buy_url_kind: ProductSearchLinkKind | Unset = UNSET
    price: ProductSearchMoney | Unset = UNSET
    delivery: None | str | Unset = UNSET
    total_price: ProductSearchMoney | Unset = UNSET
    rating: float | None | Unset = UNSET
    reviews: int | None | Unset = UNSET
    details: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        title = self.title

        seller = self.seller

        merchant_domain: None | str | Unset
        if isinstance(self.merchant_domain, Unset):
            merchant_domain = UNSET
        else:
            merchant_domain = self.merchant_domain

        buy_url: None | str | Unset
        if isinstance(self.buy_url, Unset):
            buy_url = UNSET
        else:
            buy_url = self.buy_url

        buy_url_kind: str | Unset = UNSET
        if not isinstance(self.buy_url_kind, Unset):
            buy_url_kind = self.buy_url_kind.value

        price: dict[str, Any] | Unset = UNSET
        if not isinstance(self.price, Unset):
            price = self.price.to_dict()

        delivery: None | str | Unset
        if isinstance(self.delivery, Unset):
            delivery = UNSET
        else:
            delivery = self.delivery

        total_price: dict[str, Any] | Unset = UNSET
        if not isinstance(self.total_price, Unset):
            total_price = self.total_price.to_dict()

        rating: float | None | Unset
        if isinstance(self.rating, Unset):
            rating = UNSET
        else:
            rating = self.rating

        reviews: int | None | Unset
        if isinstance(self.reviews, Unset):
            reviews = UNSET
        else:
            reviews = self.reviews

        details: list[str] | Unset = UNSET
        if not isinstance(self.details, Unset):
            details = self.details

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "title": title,
                "seller": seller,
            }
        )
        if merchant_domain is not UNSET:
            field_dict["merchant_domain"] = merchant_domain
        if buy_url is not UNSET:
            field_dict["buy_url"] = buy_url
        if buy_url_kind is not UNSET:
            field_dict["buy_url_kind"] = buy_url_kind
        if price is not UNSET:
            field_dict["price"] = price
        if delivery is not UNSET:
            field_dict["delivery"] = delivery
        if total_price is not UNSET:
            field_dict["total_price"] = total_price
        if rating is not UNSET:
            field_dict["rating"] = rating
        if reviews is not UNSET:
            field_dict["reviews"] = reviews
        if details is not UNSET:
            field_dict["details"] = details

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.product_search_money import ProductSearchMoney  # noqa: PLC0415

        d = dict(src_dict)
        title = d.pop("title")

        seller = d.pop("seller")

        def _parse_merchant_domain(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        merchant_domain = _parse_merchant_domain(d.pop("merchant_domain", UNSET))

        def _parse_buy_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        buy_url = _parse_buy_url(d.pop("buy_url", UNSET))

        _buy_url_kind = d.pop("buy_url_kind", UNSET)
        buy_url_kind: ProductSearchLinkKind | Unset
        if isinstance(_buy_url_kind, Unset):
            buy_url_kind = UNSET
        else:
            buy_url_kind = ProductSearchLinkKind(_buy_url_kind)

        _price = d.pop("price", UNSET)
        price: ProductSearchMoney | Unset
        if isinstance(_price, Unset):
            price = UNSET
        else:
            price = ProductSearchMoney.from_dict(_price)

        def _parse_delivery(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        delivery = _parse_delivery(d.pop("delivery", UNSET))

        _total_price = d.pop("total_price", UNSET)
        total_price: ProductSearchMoney | Unset
        if isinstance(_total_price, Unset):
            total_price = UNSET
        else:
            total_price = ProductSearchMoney.from_dict(_total_price)

        def _parse_rating(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        rating = _parse_rating(d.pop("rating", UNSET))

        def _parse_reviews(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        reviews = _parse_reviews(d.pop("reviews", UNSET))

        details = cast(list[str], d.pop("details", UNSET))

        product_search_offer = cls(
            title=title,
            seller=seller,
            merchant_domain=merchant_domain,
            buy_url=buy_url,
            buy_url_kind=buy_url_kind,
            price=price,
            delivery=delivery,
            total_price=total_price,
            rating=rating,
            reviews=reviews,
            details=details,
        )

        product_search_offer.additional_properties = d
        return product_search_offer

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
