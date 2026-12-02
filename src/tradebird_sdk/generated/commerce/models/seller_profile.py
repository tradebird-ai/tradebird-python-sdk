from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.seller_company_size import SellerCompanySize
from ..models.seller_profile_object import SellerProfileObject
from ..models.seller_profile_publish_state import SellerProfilePublishState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.seller_profile_extensions import SellerProfileExtensions
    from ..models.seller_profile_location import SellerProfileLocation


T = TypeVar("T", bound="SellerProfile")


@_attrs_define
class SellerProfile:
    """
    Attributes:
        object_ (SellerProfileObject):
        id (UUID):
        tenant_id (UUID):
        display_name (str):
        industries (list[str]):
        locations (list[SellerProfileLocation]):
        publish_state (SellerProfilePublishState):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        marketplace_company_id (None | Unset | UUID):
        tagline (str | Unset):
        description (str | Unset):
        company_size (SellerCompanySize | Unset): Standard employee-count band used for filtering and display.
        founded_year (int | None | Unset):
        headquarters_location (str | Unset):
        website (str | Unset):
        cover_media_id (None | Unset | UUID):
        last_published_at (datetime.datetime | None | Unset):
        published_publication_id (None | Unset | UUID):
        extensions (SellerProfileExtensions | Unset):
    """

    object_: SellerProfileObject
    id: UUID
    tenant_id: UUID
    display_name: str
    industries: list[str]
    locations: list[SellerProfileLocation]
    publish_state: SellerProfilePublishState
    created_at: datetime.datetime
    updated_at: datetime.datetime
    marketplace_company_id: None | Unset | UUID = UNSET
    tagline: str | Unset = UNSET
    description: str | Unset = UNSET
    company_size: SellerCompanySize | Unset = UNSET
    founded_year: int | None | Unset = UNSET
    headquarters_location: str | Unset = UNSET
    website: str | Unset = UNSET
    cover_media_id: None | Unset | UUID = UNSET
    last_published_at: datetime.datetime | None | Unset = UNSET
    published_publication_id: None | Unset | UUID = UNSET
    extensions: SellerProfileExtensions | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        tenant_id = str(self.tenant_id)

        display_name = self.display_name

        industries = self.industries

        locations = []
        for locations_item_data in self.locations:
            locations_item = locations_item_data.to_dict()
            locations.append(locations_item)

        publish_state = self.publish_state.value

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        marketplace_company_id: None | str | Unset
        if isinstance(self.marketplace_company_id, Unset):
            marketplace_company_id = UNSET
        elif isinstance(self.marketplace_company_id, UUID):
            marketplace_company_id = str(self.marketplace_company_id)
        else:
            marketplace_company_id = self.marketplace_company_id

        tagline = self.tagline

        description = self.description

        company_size: str | Unset = UNSET
        if not isinstance(self.company_size, Unset):
            company_size = self.company_size.value

        founded_year: int | None | Unset
        if isinstance(self.founded_year, Unset):
            founded_year = UNSET
        else:
            founded_year = self.founded_year

        headquarters_location = self.headquarters_location

        website = self.website

        cover_media_id: None | str | Unset
        if isinstance(self.cover_media_id, Unset):
            cover_media_id = UNSET
        elif isinstance(self.cover_media_id, UUID):
            cover_media_id = str(self.cover_media_id)
        else:
            cover_media_id = self.cover_media_id

        last_published_at: None | str | Unset
        if isinstance(self.last_published_at, Unset):
            last_published_at = UNSET
        elif isinstance(self.last_published_at, datetime.datetime):
            last_published_at = self.last_published_at.isoformat()
        else:
            last_published_at = self.last_published_at

        published_publication_id: None | str | Unset
        if isinstance(self.published_publication_id, Unset):
            published_publication_id = UNSET
        elif isinstance(self.published_publication_id, UUID):
            published_publication_id = str(self.published_publication_id)
        else:
            published_publication_id = self.published_publication_id

        extensions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.extensions, Unset):
            extensions = self.extensions.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "tenant_id": tenant_id,
                "display_name": display_name,
                "industries": industries,
                "locations": locations,
                "publish_state": publish_state,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if marketplace_company_id is not UNSET:
            field_dict["marketplace_company_id"] = marketplace_company_id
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
        if last_published_at is not UNSET:
            field_dict["last_published_at"] = last_published_at
        if published_publication_id is not UNSET:
            field_dict["published_publication_id"] = published_publication_id
        if extensions is not UNSET:
            field_dict["extensions"] = extensions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.seller_profile_extensions import SellerProfileExtensions  # noqa: PLC0415
        from ..models.seller_profile_location import SellerProfileLocation  # noqa: PLC0415

        d = dict(src_dict)
        object_ = SellerProfileObject(d.pop("object"))

        id = UUID(d.pop("id"))

        tenant_id = UUID(d.pop("tenant_id"))

        display_name = d.pop("display_name")

        industries = cast(list[str], d.pop("industries"))

        locations = []
        _locations = d.pop("locations")
        for locations_item_data in _locations:
            locations_item = SellerProfileLocation.from_dict(locations_item_data)

            locations.append(locations_item)

        publish_state = SellerProfilePublishState(d.pop("publish_state"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_marketplace_company_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                marketplace_company_id_type_0 = UUID(data)

                return marketplace_company_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        marketplace_company_id = _parse_marketplace_company_id(
            d.pop("marketplace_company_id", UNSET)
        )

        tagline = d.pop("tagline", UNSET)

        description = d.pop("description", UNSET)

        _company_size = d.pop("company_size", UNSET)
        company_size: SellerCompanySize | Unset
        if isinstance(_company_size, Unset):
            company_size = UNSET
        else:
            company_size = SellerCompanySize(_company_size)

        def _parse_founded_year(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        founded_year = _parse_founded_year(d.pop("founded_year", UNSET))

        headquarters_location = d.pop("headquarters_location", UNSET)

        website = d.pop("website", UNSET)

        def _parse_cover_media_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                cover_media_id_type_0 = UUID(data)

                return cover_media_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        cover_media_id = _parse_cover_media_id(d.pop("cover_media_id", UNSET))

        def _parse_last_published_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_published_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_published_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_published_at = _parse_last_published_at(d.pop("last_published_at", UNSET))

        def _parse_published_publication_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                published_publication_id_type_0 = UUID(data)

                return published_publication_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        published_publication_id = _parse_published_publication_id(
            d.pop("published_publication_id", UNSET)
        )

        _extensions = d.pop("extensions", UNSET)
        extensions: SellerProfileExtensions | Unset
        if isinstance(_extensions, Unset):
            extensions = UNSET
        else:
            extensions = SellerProfileExtensions.from_dict(_extensions)

        seller_profile = cls(
            object_=object_,
            id=id,
            tenant_id=tenant_id,
            display_name=display_name,
            industries=industries,
            locations=locations,
            publish_state=publish_state,
            created_at=created_at,
            updated_at=updated_at,
            marketplace_company_id=marketplace_company_id,
            tagline=tagline,
            description=description,
            company_size=company_size,
            founded_year=founded_year,
            headquarters_location=headquarters_location,
            website=website,
            cover_media_id=cover_media_id,
            last_published_at=last_published_at,
            published_publication_id=published_publication_id,
            extensions=extensions,
        )

        seller_profile.additional_properties = d
        return seller_profile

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
