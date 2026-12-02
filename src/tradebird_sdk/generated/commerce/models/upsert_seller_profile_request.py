from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.seller_company_size import SellerCompanySize
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.seller_profile_brand_images import SellerProfileBrandImages
    from ..models.seller_profile_location import SellerProfileLocation


T = TypeVar("T", bound="UpsertSellerProfileRequest")


@_attrs_define
class UpsertSellerProfileRequest:
    """Complete replacement of the editable private company profile. Omitted fields are invalid.

    Attributes:
        display_name (str):
        tagline (str):
        description (str):
        industries (list[str]):
        company_size (None | SellerCompanySize):
        founded_year (int | None):
        locations (list[SellerProfileLocation]):
        website (str):
        cover_media_id (None | UUID):
        expected_draft_revision (str):
        brand_images (SellerProfileBrandImages | Unset): Replace the logo and cover selections together. Null removes a
            selection; omitting this object preserves the current logo.
    """

    display_name: str
    tagline: str
    description: str
    industries: list[str]
    company_size: None | SellerCompanySize
    founded_year: int | None
    locations: list[SellerProfileLocation]
    website: str
    cover_media_id: None | UUID
    expected_draft_revision: str
    brand_images: SellerProfileBrandImages | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        display_name = self.display_name

        tagline = self.tagline

        description = self.description

        industries = self.industries

        company_size: None | str
        if isinstance(self.company_size, SellerCompanySize):
            company_size = self.company_size.value
        else:
            company_size = self.company_size

        founded_year: int | None
        founded_year = self.founded_year

        locations = []
        for locations_item_data in self.locations:
            locations_item = locations_item_data.to_dict()
            locations.append(locations_item)

        website = self.website

        cover_media_id: None | str
        if isinstance(self.cover_media_id, UUID):
            cover_media_id = str(self.cover_media_id)
        else:
            cover_media_id = self.cover_media_id

        expected_draft_revision = self.expected_draft_revision

        brand_images: dict[str, Any] | Unset = UNSET
        if not isinstance(self.brand_images, Unset):
            brand_images = self.brand_images.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "display_name": display_name,
                "tagline": tagline,
                "description": description,
                "industries": industries,
                "company_size": company_size,
                "founded_year": founded_year,
                "locations": locations,
                "website": website,
                "cover_media_id": cover_media_id,
                "expected_draft_revision": expected_draft_revision,
            }
        )
        if brand_images is not UNSET:
            field_dict["brand_images"] = brand_images

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.seller_profile_brand_images import SellerProfileBrandImages  # noqa: PLC0415
        from ..models.seller_profile_location import SellerProfileLocation  # noqa: PLC0415

        d = dict(src_dict)
        display_name = d.pop("display_name")

        tagline = d.pop("tagline")

        description = d.pop("description")

        industries = cast(list[str], d.pop("industries"))

        def _parse_company_size(data: object) -> None | SellerCompanySize:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                company_size_type_1 = SellerCompanySize(data)

                return company_size_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SellerCompanySize, data)

        company_size = _parse_company_size(d.pop("company_size"))

        def _parse_founded_year(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        founded_year = _parse_founded_year(d.pop("founded_year"))

        locations = []
        _locations = d.pop("locations")
        for locations_item_data in _locations:
            locations_item = SellerProfileLocation.from_dict(locations_item_data)

            locations.append(locations_item)

        website = d.pop("website")

        def _parse_cover_media_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cover_media_id_type_0 = UUID(data)

                return cover_media_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        cover_media_id = _parse_cover_media_id(d.pop("cover_media_id"))

        expected_draft_revision = d.pop("expected_draft_revision")

        _brand_images = d.pop("brand_images", UNSET)
        brand_images: SellerProfileBrandImages | Unset
        if isinstance(_brand_images, Unset):
            brand_images = UNSET
        else:
            brand_images = SellerProfileBrandImages.from_dict(_brand_images)

        upsert_seller_profile_request = cls(
            display_name=display_name,
            tagline=tagline,
            description=description,
            industries=industries,
            company_size=company_size,
            founded_year=founded_year,
            locations=locations,
            website=website,
            cover_media_id=cover_media_id,
            expected_draft_revision=expected_draft_revision,
            brand_images=brand_images,
        )

        upsert_seller_profile_request.additional_properties = d
        return upsert_seller_profile_request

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
