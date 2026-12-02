from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.marketplace_category_root_kind import MarketplaceCategoryRootKind

T = TypeVar("T", bound="MarketplaceSellerProfileCategoryLink")


@_attrs_define
class MarketplaceSellerProfileCategoryLink:
    """
    Attributes:
        root_kind (MarketplaceCategoryRootKind):
        name (str):
        slug (str):
        url (str):
        depth (int):
    """

    root_kind: MarketplaceCategoryRootKind
    name: str
    slug: str
    url: str
    depth: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        root_kind = self.root_kind.value

        name = self.name

        slug = self.slug

        url = self.url

        depth = self.depth

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "rootKind": root_kind,
                "name": name,
                "slug": slug,
                "url": url,
                "depth": depth,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        root_kind = MarketplaceCategoryRootKind(d.pop("rootKind"))

        name = d.pop("name")

        slug = d.pop("slug")

        url = d.pop("url")

        depth = d.pop("depth")

        marketplace_seller_profile_category_link = cls(
            root_kind=root_kind,
            name=name,
            slug=slug,
            url=url,
            depth=depth,
        )

        marketplace_seller_profile_category_link.additional_properties = d
        return marketplace_seller_profile_category_link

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
