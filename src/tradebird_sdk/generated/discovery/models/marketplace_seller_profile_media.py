from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.marketplace_seller_profile_media_item import MarketplaceSellerProfileMediaItem


T = TypeVar("T", bound="MarketplaceSellerProfileMedia")


@_attrs_define
class MarketplaceSellerProfileMedia:
    """
    Attributes:
        logo (MarketplaceSellerProfileMediaItem | None):
        cover (MarketplaceSellerProfileMediaItem | None):
        gallery (list[MarketplaceSellerProfileMediaItem]):
    """

    logo: MarketplaceSellerProfileMediaItem | None
    cover: MarketplaceSellerProfileMediaItem | None
    gallery: list[MarketplaceSellerProfileMediaItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.marketplace_seller_profile_media_item import (
            MarketplaceSellerProfileMediaItem,  # noqa: PLC0415
        )

        logo: dict[str, Any] | None
        if isinstance(self.logo, MarketplaceSellerProfileMediaItem):
            logo = self.logo.to_dict()
        else:
            logo = self.logo

        cover: dict[str, Any] | None
        if isinstance(self.cover, MarketplaceSellerProfileMediaItem):
            cover = self.cover.to_dict()
        else:
            cover = self.cover

        gallery = []
        for gallery_item_data in self.gallery:
            gallery_item = gallery_item_data.to_dict()
            gallery.append(gallery_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "logo": logo,
                "cover": cover,
                "gallery": gallery,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_seller_profile_media_item import (
            MarketplaceSellerProfileMediaItem,  # noqa: PLC0415
        )

        d = dict(src_dict)

        def _parse_logo(data: object) -> MarketplaceSellerProfileMediaItem | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                logo_type_0 = MarketplaceSellerProfileMediaItem.from_dict(data)

                return logo_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketplaceSellerProfileMediaItem | None, data)

        logo = _parse_logo(d.pop("logo"))

        def _parse_cover(data: object) -> MarketplaceSellerProfileMediaItem | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                cover_type_0 = MarketplaceSellerProfileMediaItem.from_dict(data)

                return cover_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketplaceSellerProfileMediaItem | None, data)

        cover = _parse_cover(d.pop("cover"))

        gallery = []
        _gallery = d.pop("gallery")
        for gallery_item_data in _gallery:
            gallery_item = MarketplaceSellerProfileMediaItem.from_dict(gallery_item_data)

            gallery.append(gallery_item)

        marketplace_seller_profile_media = cls(
            logo=logo,
            cover=cover,
            gallery=gallery,
        )

        marketplace_seller_profile_media.additional_properties = d
        return marketplace_seller_profile_media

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
