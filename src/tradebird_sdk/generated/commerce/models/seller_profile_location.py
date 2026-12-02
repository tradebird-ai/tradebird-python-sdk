from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.seller_location_precision import SellerLocationPrecision
from ..models.seller_location_public_representation import SellerLocationPublicRepresentation
from ..types import UNSET, Unset

T = TypeVar("T", bound="SellerProfileLocation")


@_attrs_define
class SellerProfileLocation:
    """
    Attributes:
        display_address (str):
        country_code (str):
        public_representation (SellerLocationPublicRepresentation):
        is_headquarters (bool):
        sort_order (int):
        label (str | Unset):
        address_line_1 (str | Unset):
        address_line_2 (str | Unset):
        locality (str | Unset):
        administrative_area (str | Unset):
        postal_code (str | Unset):
        latitude (float | None | Unset):
        longitude (float | None | Unset):
        coordinate_precision (None | SellerLocationPrecision | Unset):
        service_area (str | Unset):
    """

    display_address: str
    country_code: str
    public_representation: SellerLocationPublicRepresentation
    is_headquarters: bool
    sort_order: int
    label: str | Unset = UNSET
    address_line_1: str | Unset = UNSET
    address_line_2: str | Unset = UNSET
    locality: str | Unset = UNSET
    administrative_area: str | Unset = UNSET
    postal_code: str | Unset = UNSET
    latitude: float | None | Unset = UNSET
    longitude: float | None | Unset = UNSET
    coordinate_precision: None | SellerLocationPrecision | Unset = UNSET
    service_area: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        display_address = self.display_address

        country_code = self.country_code

        public_representation = self.public_representation.value

        is_headquarters = self.is_headquarters

        sort_order = self.sort_order

        label = self.label

        address_line_1 = self.address_line_1

        address_line_2 = self.address_line_2

        locality = self.locality

        administrative_area = self.administrative_area

        postal_code = self.postal_code

        latitude: float | None | Unset
        if isinstance(self.latitude, Unset):
            latitude = UNSET
        else:
            latitude = self.latitude

        longitude: float | None | Unset
        if isinstance(self.longitude, Unset):
            longitude = UNSET
        else:
            longitude = self.longitude

        coordinate_precision: None | str | Unset
        if isinstance(self.coordinate_precision, Unset):
            coordinate_precision = UNSET
        elif isinstance(self.coordinate_precision, SellerLocationPrecision):
            coordinate_precision = self.coordinate_precision.value
        else:
            coordinate_precision = self.coordinate_precision

        service_area = self.service_area

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "display_address": display_address,
                "country_code": country_code,
                "public_representation": public_representation,
                "is_headquarters": is_headquarters,
                "sort_order": sort_order,
            }
        )
        if label is not UNSET:
            field_dict["label"] = label
        if address_line_1 is not UNSET:
            field_dict["address_line_1"] = address_line_1
        if address_line_2 is not UNSET:
            field_dict["address_line_2"] = address_line_2
        if locality is not UNSET:
            field_dict["locality"] = locality
        if administrative_area is not UNSET:
            field_dict["administrative_area"] = administrative_area
        if postal_code is not UNSET:
            field_dict["postal_code"] = postal_code
        if latitude is not UNSET:
            field_dict["latitude"] = latitude
        if longitude is not UNSET:
            field_dict["longitude"] = longitude
        if coordinate_precision is not UNSET:
            field_dict["coordinate_precision"] = coordinate_precision
        if service_area is not UNSET:
            field_dict["service_area"] = service_area

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        display_address = d.pop("display_address")

        country_code = d.pop("country_code")

        public_representation = SellerLocationPublicRepresentation(d.pop("public_representation"))

        is_headquarters = d.pop("is_headquarters")

        sort_order = d.pop("sort_order")

        label = d.pop("label", UNSET)

        address_line_1 = d.pop("address_line_1", UNSET)

        address_line_2 = d.pop("address_line_2", UNSET)

        locality = d.pop("locality", UNSET)

        administrative_area = d.pop("administrative_area", UNSET)

        postal_code = d.pop("postal_code", UNSET)

        def _parse_latitude(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        latitude = _parse_latitude(d.pop("latitude", UNSET))

        def _parse_longitude(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        longitude = _parse_longitude(d.pop("longitude", UNSET))

        def _parse_coordinate_precision(data: object) -> None | SellerLocationPrecision | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                coordinate_precision_type_1 = SellerLocationPrecision(data)

                return coordinate_precision_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SellerLocationPrecision | Unset, data)

        coordinate_precision = _parse_coordinate_precision(d.pop("coordinate_precision", UNSET))

        service_area = d.pop("service_area", UNSET)

        seller_profile_location = cls(
            display_address=display_address,
            country_code=country_code,
            public_representation=public_representation,
            is_headquarters=is_headquarters,
            sort_order=sort_order,
            label=label,
            address_line_1=address_line_1,
            address_line_2=address_line_2,
            locality=locality,
            administrative_area=administrative_area,
            postal_code=postal_code,
            latitude=latitude,
            longitude=longitude,
            coordinate_precision=coordinate_precision,
            service_area=service_area,
        )

        seller_profile_location.additional_properties = d
        return seller_profile_location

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
