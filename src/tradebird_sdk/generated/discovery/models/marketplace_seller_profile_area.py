from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.marketplace_seller_profile_area_family_concept import (
        MarketplaceSellerProfileAreaFamilyConcept,
    )
    from ..models.marketplace_seller_profile_media_item import MarketplaceSellerProfileMediaItem


T = TypeVar("T", bound="MarketplaceSellerProfileArea")


@_attrs_define
class MarketplaceSellerProfileArea:
    """
    Attributes:
        id (str):
        name (str):
        summary (str):
        key_details (list[str]):
        media (MarketplaceSellerProfileMediaItem | None):
        public_url (None | str):
        family_concepts (list[MarketplaceSellerProfileAreaFamilyConcept] | Unset):
    """

    id: str
    name: str
    summary: str
    key_details: list[str]
    media: MarketplaceSellerProfileMediaItem | None
    public_url: None | str
    family_concepts: list[MarketplaceSellerProfileAreaFamilyConcept] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.marketplace_seller_profile_media_item import (
            MarketplaceSellerProfileMediaItem,  # noqa: PLC0415
        )

        id = self.id

        name = self.name

        summary = self.summary

        key_details = self.key_details

        media: dict[str, Any] | None
        if isinstance(self.media, MarketplaceSellerProfileMediaItem):
            media = self.media.to_dict()
        else:
            media = self.media

        public_url: None | str
        public_url = self.public_url

        family_concepts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.family_concepts, Unset):
            family_concepts = []
            for family_concepts_item_data in self.family_concepts:
                family_concepts_item = family_concepts_item_data.to_dict()
                family_concepts.append(family_concepts_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "summary": summary,
                "keyDetails": key_details,
                "media": media,
                "publicUrl": public_url,
            }
        )
        if family_concepts is not UNSET:
            field_dict["familyConcepts"] = family_concepts

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_seller_profile_area_family_concept import (
            MarketplaceSellerProfileAreaFamilyConcept,  # noqa: PLC0415
        )
        from ..models.marketplace_seller_profile_media_item import (
            MarketplaceSellerProfileMediaItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        summary = d.pop("summary")

        key_details = cast(list[str], d.pop("keyDetails"))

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

        _family_concepts = d.pop("familyConcepts", UNSET)
        family_concepts: list[MarketplaceSellerProfileAreaFamilyConcept] | Unset = UNSET
        if _family_concepts is not UNSET:
            family_concepts = []
            for family_concepts_item_data in _family_concepts:
                family_concepts_item = MarketplaceSellerProfileAreaFamilyConcept.from_dict(
                    family_concepts_item_data
                )

                family_concepts.append(family_concepts_item)

        marketplace_seller_profile_area = cls(
            id=id,
            name=name,
            summary=summary,
            key_details=key_details,
            media=media,
            public_url=public_url,
            family_concepts=family_concepts,
        )

        marketplace_seller_profile_area.additional_properties = d
        return marketplace_seller_profile_area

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
