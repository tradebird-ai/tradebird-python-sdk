from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.marketplace_seller_profile_media_item_preferred_background import (
    MarketplaceSellerProfileMediaItemPreferredBackground,
)

T = TypeVar("T", bound="MarketplaceSellerProfileMediaItem")


@_attrs_define
class MarketplaceSellerProfileMediaItem:
    """
    Attributes:
        id (str):
        url (str):
        alt (str):
        caption (None | str):
        source_url (None | str):
        attribution (None | str):
        preferred_background (MarketplaceSellerProfileMediaItemPreferredBackground):
    """

    id: str
    url: str
    alt: str
    caption: None | str
    source_url: None | str
    attribution: None | str
    preferred_background: MarketplaceSellerProfileMediaItemPreferredBackground
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        url = self.url

        alt = self.alt

        caption: None | str
        caption = self.caption

        source_url: None | str
        source_url = self.source_url

        attribution: None | str
        attribution = self.attribution

        preferred_background = self.preferred_background.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "url": url,
                "alt": alt,
                "caption": caption,
                "sourceUrl": source_url,
                "attribution": attribution,
                "preferredBackground": preferred_background,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        url = d.pop("url")

        alt = d.pop("alt")

        def _parse_caption(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        caption = _parse_caption(d.pop("caption"))

        def _parse_source_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        source_url = _parse_source_url(d.pop("sourceUrl"))

        def _parse_attribution(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        attribution = _parse_attribution(d.pop("attribution"))

        preferred_background = MarketplaceSellerProfileMediaItemPreferredBackground(
            d.pop("preferredBackground")
        )

        marketplace_seller_profile_media_item = cls(
            id=id,
            url=url,
            alt=alt,
            caption=caption,
            source_url=source_url,
            attribution=attribution,
            preferred_background=preferred_background,
        )

        marketplace_seller_profile_media_item.additional_properties = d
        return marketplace_seller_profile_media_item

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
