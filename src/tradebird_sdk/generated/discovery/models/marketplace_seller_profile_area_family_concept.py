from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.marketplace_category_root_kind import MarketplaceCategoryRootKind

if TYPE_CHECKING:
    from ..models.marketplace_seller_profile_category_link import (
        MarketplaceSellerProfileCategoryLink,
    )
    from ..models.marketplace_seller_profile_media_item import MarketplaceSellerProfileMediaItem


T = TypeVar("T", bound="MarketplaceSellerProfileAreaFamilyConcept")


@_attrs_define
class MarketplaceSellerProfileAreaFamilyConcept:
    """
    Attributes:
        id (str):
        root_kind (MarketplaceCategoryRootKind):
        name (str):
        source_path (list[str]):
        media (MarketplaceSellerProfileMediaItem | None):
        public_url (None | str):
        category (MarketplaceSellerProfileCategoryLink | None):
    """

    id: str
    root_kind: MarketplaceCategoryRootKind
    name: str
    source_path: list[str]
    media: MarketplaceSellerProfileMediaItem | None
    public_url: None | str
    category: MarketplaceSellerProfileCategoryLink | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.marketplace_seller_profile_category_link import (
            MarketplaceSellerProfileCategoryLink,  # noqa: PLC0415
        )
        from ..models.marketplace_seller_profile_media_item import (
            MarketplaceSellerProfileMediaItem,  # noqa: PLC0415
        )

        id = self.id

        root_kind = self.root_kind.value

        name = self.name

        source_path = self.source_path

        media: dict[str, Any] | None
        if isinstance(self.media, MarketplaceSellerProfileMediaItem):
            media = self.media.to_dict()
        else:
            media = self.media

        public_url: None | str
        public_url = self.public_url

        category: dict[str, Any] | None
        if isinstance(self.category, MarketplaceSellerProfileCategoryLink):
            category = self.category.to_dict()
        else:
            category = self.category

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "rootKind": root_kind,
                "name": name,
                "sourcePath": source_path,
                "media": media,
                "publicUrl": public_url,
                "category": category,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_seller_profile_category_link import (
            MarketplaceSellerProfileCategoryLink,  # noqa: PLC0415
        )
        from ..models.marketplace_seller_profile_media_item import (
            MarketplaceSellerProfileMediaItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = d.pop("id")

        root_kind = MarketplaceCategoryRootKind(d.pop("rootKind"))

        name = d.pop("name")

        source_path = cast(list[str], d.pop("sourcePath"))

        def _parse_media(data: object) -> MarketplaceSellerProfileMediaItem | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                media_type_0 = MarketplaceSellerProfileMediaItem.from_dict(data)

                return media_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketplaceSellerProfileMediaItem | None, data)

        media = _parse_media(d.pop("media"))

        def _parse_public_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        public_url = _parse_public_url(d.pop("publicUrl"))

        def _parse_category(data: object) -> MarketplaceSellerProfileCategoryLink | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                category_type_0 = MarketplaceSellerProfileCategoryLink.from_dict(data)

                return category_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketplaceSellerProfileCategoryLink | None, data)

        category = _parse_category(d.pop("category"))

        marketplace_seller_profile_area_family_concept = cls(
            id=id,
            root_kind=root_kind,
            name=name,
            source_path=source_path,
            media=media,
            public_url=public_url,
            category=category,
        )

        marketplace_seller_profile_area_family_concept.additional_properties = d
        return marketplace_seller_profile_area_family_concept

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
