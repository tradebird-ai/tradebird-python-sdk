from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.seller_company_size import SellerCompanySize
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.seller_profile_location import SellerProfileLocation


T = TypeVar("T", bound="PublishedSellerProfile")


@_attrs_define
class PublishedSellerProfile:
    """
    Attributes:
        display_name (str):
        industries (list[str]):
        applications (list[str]):
        materials (list[str]):
        processes (list[str]):
        certifications (list[str]):
        service_areas (list[str]):
        specialties (list[str]):
        locations (list[SellerProfileLocation]):
        id (UUID | Unset):
        tagline (str | Unset):
        description (str | Unset):
        company_size (SellerCompanySize | Unset): Standard employee-count band used for filtering and display.
        founded_year (int | Unset):
        headquarters_location (str | Unset):
        website (str | Unset):
        cover_media_id (UUID | Unset):
    """

    display_name: str
    industries: list[str]
    applications: list[str]
    materials: list[str]
    processes: list[str]
    certifications: list[str]
    service_areas: list[str]
    specialties: list[str]
    locations: list[SellerProfileLocation]
    id: UUID | Unset = UNSET
    tagline: str | Unset = UNSET
    description: str | Unset = UNSET
    company_size: SellerCompanySize | Unset = UNSET
    founded_year: int | Unset = UNSET
    headquarters_location: str | Unset = UNSET
    website: str | Unset = UNSET
    cover_media_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        display_name = self.display_name

        industries = self.industries

        applications = self.applications

        materials = self.materials

        processes = self.processes

        certifications = self.certifications

        service_areas = self.service_areas

        specialties = self.specialties

        locations = []
        for locations_item_data in self.locations:
            locations_item = locations_item_data.to_dict()
            locations.append(locations_item)

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        tagline = self.tagline

        description = self.description

        company_size: str | Unset = UNSET
        if not isinstance(self.company_size, Unset):
            company_size = self.company_size.value

        founded_year = self.founded_year

        headquarters_location = self.headquarters_location

        website = self.website

        cover_media_id: str | Unset = UNSET
        if not isinstance(self.cover_media_id, Unset):
            cover_media_id = str(self.cover_media_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "display_name": display_name,
                "industries": industries,
                "applications": applications,
                "materials": materials,
                "processes": processes,
                "certifications": certifications,
                "service_areas": service_areas,
                "specialties": specialties,
                "locations": locations,
            }
        )
        if id is not UNSET:
            field_dict["id"] = id
        if tagline is not UNSET:
            field_dict["tagline"] = tagline
        if description is not UNSET:
            field_dict["description"] = description
        if company_size is not UNSET:
            field_dict["company_size"] = company_size
        if founded_year is not UNSET:
            field_dict["founded_year"] = founded_year
        if headquarters_location is not UNSET:
            field_dict["headquarters_location"] = headquarters_location
        if website is not UNSET:
            field_dict["website"] = website
        if cover_media_id is not UNSET:
            field_dict["cover_media_id"] = cover_media_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.seller_profile_location import SellerProfileLocation  # noqa: PLC0415

        d = dict(src_dict)
        display_name = d.pop("display_name")

        industries = cast(list[str], d.pop("industries"))

        applications = cast(list[str], d.pop("applications"))

        materials = cast(list[str], d.pop("materials"))

        processes = cast(list[str], d.pop("processes"))

        certifications = cast(list[str], d.pop("certifications"))

        service_areas = cast(list[str], d.pop("service_areas"))

        specialties = cast(list[str], d.pop("specialties"))

        locations = []
        _locations = d.pop("locations")
        for locations_item_data in _locations:
            locations_item = SellerProfileLocation.from_dict(locations_item_data)

            locations.append(locations_item)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        tagline = d.pop("tagline", UNSET)

        description = d.pop("description", UNSET)

        _company_size = d.pop("company_size", UNSET)
        company_size: SellerCompanySize | Unset
        if isinstance(_company_size, Unset):
            company_size = UNSET
        else:
            company_size = SellerCompanySize(_company_size)

        founded_year = d.pop("founded_year", UNSET)

        headquarters_location = d.pop("headquarters_location", UNSET)

        website = d.pop("website", UNSET)

        _cover_media_id = d.pop("cover_media_id", UNSET)
        cover_media_id: UUID | Unset
        if isinstance(_cover_media_id, Unset):
            cover_media_id = UNSET
        else:
            cover_media_id = UUID(_cover_media_id)

        published_seller_profile = cls(
            display_name=display_name,
            industries=industries,
            applications=applications,
            materials=materials,
            processes=processes,
            certifications=certifications,
            service_areas=service_areas,
            specialties=specialties,
            locations=locations,
            id=id,
            tagline=tagline,
            description=description,
            company_size=company_size,
            founded_year=founded_year,
            headquarters_location=headquarters_location,
            website=website,
            cover_media_id=cover_media_id,
        )

        published_seller_profile.additional_properties = d
        return published_seller_profile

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
