from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.product_search_link_kind import ProductSearchLinkKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.product_search_money import ProductSearchMoney
    from ..models.product_search_offer import ProductSearchOffer


T = TypeVar("T", bound="ProductSearchItem")


@_attrs_define
class ProductSearchItem:
    """
    Attributes:
        id (str): Stable deterministic ID within this normalized result set.
        title (str):
        source (str): Provider result block, for example shopping_ads or shopping_results.
        image_url (None | str | Unset):
        price (ProductSearchMoney | Unset):
        seller (None | str | Unset):
        merchant_domain (None | str | Unset):
        buy_url (None | str | Unset):
        buy_url_kind (ProductSearchLinkKind | Unset):
        product_url (None | str | Unset):
        delivery (None | str | Unset):
        rating (float | None | Unset):
        reviews (int | None | Unset):
        condition (None | str | Unset):
        offers_count (int | None | Unset):
        offers (list[ProductSearchOffer] | Unset):
        offer_lookup_key (None | str | Unset): Opaque backend lookup key for lazy merchant-offer hydration.
        provider_product_id (None | str | Unset):
        provider_token (None | str | Unset):
    """

    id: str
    title: str
    source: str
    image_url: None | str | Unset = UNSET
    price: ProductSearchMoney | Unset = UNSET
    seller: None | str | Unset = UNSET
    merchant_domain: None | str | Unset = UNSET
    buy_url: None | str | Unset = UNSET
    buy_url_kind: ProductSearchLinkKind | Unset = UNSET
    product_url: None | str | Unset = UNSET
    delivery: None | str | Unset = UNSET
    rating: float | None | Unset = UNSET
    reviews: int | None | Unset = UNSET
    condition: None | str | Unset = UNSET
    offers_count: int | None | Unset = UNSET
    offers: list[ProductSearchOffer] | Unset = UNSET
    offer_lookup_key: None | str | Unset = UNSET
    provider_product_id: None | str | Unset = UNSET
    provider_token: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        title = self.title

        source = self.source

        image_url: None | str | Unset
        if isinstance(self.image_url, Unset):
            image_url = UNSET
        else:
            image_url = self.image_url

        price: dict[str, Any] | Unset = UNSET
        if not isinstance(self.price, Unset):
            price = self.price.to_dict()

        seller: None | str | Unset
        if isinstance(self.seller, Unset):
            seller = UNSET
        else:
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

        product_url: None | str | Unset
        if isinstance(self.product_url, Unset):
            product_url = UNSET
        else:
            product_url = self.product_url

        delivery: None | str | Unset
        if isinstance(self.delivery, Unset):
            delivery = UNSET
        else:
            delivery = self.delivery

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

        condition: None | str | Unset
        if isinstance(self.condition, Unset):
            condition = UNSET
        else:
            condition = self.condition

        offers_count: int | None | Unset
        if isinstance(self.offers_count, Unset):
            offers_count = UNSET
        else:
            offers_count = self.offers_count

        offers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.offers, Unset):
            offers = []
            for offers_item_data in self.offers:
                offers_item = offers_item_data.to_dict()
                offers.append(offers_item)

        offer_lookup_key: None | str | Unset
        if isinstance(self.offer_lookup_key, Unset):
            offer_lookup_key = UNSET
        else:
            offer_lookup_key = self.offer_lookup_key

        provider_product_id: None | str | Unset
        if isinstance(self.provider_product_id, Unset):
            provider_product_id = UNSET
        else:
            provider_product_id = self.provider_product_id

        provider_token: None | str | Unset
        if isinstance(self.provider_token, Unset):
            provider_token = UNSET
        else:
            provider_token = self.provider_token

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "title": title,
                "source": source,
            }
        )
        if image_url is not UNSET:
            field_dict["image_url"] = image_url
        if price is not UNSET:
            field_dict["price"] = price
        if seller is not UNSET:
            field_dict["seller"] = seller
        if merchant_domain is not UNSET:
            field_dict["merchant_domain"] = merchant_domain
        if buy_url is not UNSET:
            field_dict["buy_url"] = buy_url
        if buy_url_kind is not UNSET:
            field_dict["buy_url_kind"] = buy_url_kind
        if product_url is not UNSET:
            field_dict["product_url"] = product_url
        if delivery is not UNSET:
            field_dict["delivery"] = delivery
        if rating is not UNSET:
            field_dict["rating"] = rating
        if reviews is not UNSET:
            field_dict["reviews"] = reviews
        if condition is not UNSET:
            field_dict["condition"] = condition
        if offers_count is not UNSET:
            field_dict["offers_count"] = offers_count
        if offers is not UNSET:
            field_dict["offers"] = offers
        if offer_lookup_key is not UNSET:
            field_dict["offer_lookup_key"] = offer_lookup_key
        if provider_product_id is not UNSET:
            field_dict["provider_product_id"] = provider_product_id
        if provider_token is not UNSET:
            field_dict["provider_token"] = provider_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.product_search_money import ProductSearchMoney  # noqa: PLC0415
        from ..models.product_search_offer import ProductSearchOffer  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        title = d.pop("title")

        source = d.pop("source")

        def _parse_image_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_url = _parse_image_url(d.pop("image_url", UNSET))

        _price = d.pop("price", UNSET)
        price: ProductSearchMoney | Unset
        if isinstance(_price, Unset):
            price = UNSET
        else:
            price = ProductSearchMoney.from_dict(_price)

        def _parse_seller(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        seller = _parse_seller(d.pop("seller", UNSET))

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

        def _parse_product_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_url = _parse_product_url(d.pop("product_url", UNSET))

        def _parse_delivery(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        delivery = _parse_delivery(d.pop("delivery", UNSET))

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

        def _parse_condition(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        condition = _parse_condition(d.pop("condition", UNSET))

        def _parse_offers_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        offers_count = _parse_offers_count(d.pop("offers_count", UNSET))

        _offers = d.pop("offers", UNSET)
        offers: list[ProductSearchOffer] | Unset = UNSET
        if _offers is not UNSET:
            offers = []
            for offers_item_data in _offers:
                offers_item = ProductSearchOffer.from_dict(offers_item_data)

                offers.append(offers_item)

        def _parse_offer_lookup_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        offer_lookup_key = _parse_offer_lookup_key(d.pop("offer_lookup_key", UNSET))

        def _parse_provider_product_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider_product_id = _parse_provider_product_id(d.pop("provider_product_id", UNSET))

        def _parse_provider_token(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        provider_token = _parse_provider_token(d.pop("provider_token", UNSET))

        product_search_item = cls(
            id=id,
            title=title,
            source=source,
            image_url=image_url,
            price=price,
            seller=seller,
            merchant_domain=merchant_domain,
            buy_url=buy_url,
            buy_url_kind=buy_url_kind,
            product_url=product_url,
            delivery=delivery,
            rating=rating,
            reviews=reviews,
            condition=condition,
            offers_count=offers_count,
            offers=offers,
            offer_lookup_key=offer_lookup_key,
            provider_product_id=provider_product_id,
            provider_token=provider_token,
        )

        product_search_item.additional_properties = d
        return product_search_item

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
