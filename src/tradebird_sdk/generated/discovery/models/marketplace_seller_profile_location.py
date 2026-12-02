from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.marketplace_seller_profile_location_coordinate_precision_type_1 import (
    MarketplaceSellerProfileLocationCoordinatePrecisionType1,
)
from ..models.marketplace_seller_profile_location_coordinate_precision_type_2_type_1 import (
    MarketplaceSellerProfileLocationCoordinatePrecisionType2Type1,
)
from ..models.marketplace_seller_profile_location_coordinate_precision_type_3_type_1 import (
    MarketplaceSellerProfileLocationCoordinatePrecisionType3Type1,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketplaceSellerProfileLocation")


@_attrs_define
class MarketplaceSellerProfileLocation:
    """
    Attributes:
        display_address (str):
        country_code (str):
        latitude (float | None):
        longitude (float | None):
        coordinate_precision (MarketplaceSellerProfileLocationCoordinatePrecisionType1 |
            MarketplaceSellerProfileLocationCoordinatePrecisionType2Type1 |
            MarketplaceSellerProfileLocationCoordinatePrecisionType3Type1 | None):
        is_headquarters (bool):
        label (None | str | Unset):
        address_line_1 (None | str | Unset):
        address_line_2 (None | str | Unset):
        locality (None | str | Unset):
        administrative_area (None | str | Unset):
        postal_code (None | str | Unset):
    """

    display_address: str
    country_code: str
    latitude: float | None
    longitude: float | None
    coordinate_precision: (
        MarketplaceSellerProfileLocationCoordinatePrecisionType1
        | MarketplaceSellerProfileLocationCoordinatePrecisionType2Type1
        | MarketplaceSellerProfileLocationCoordinatePrecisionType3Type1
        | None
    )
    is_headquarters: bool
    label: None | str | Unset = UNSET
    address_line_1: None | str | Unset = UNSET
    address_line_2: None | str | Unset = UNSET
    locality: None | str | Unset = UNSET
    administrative_area: None | str | Unset = UNSET
    postal_code: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        display_address = self.display_address

        country_code = self.country_code

        latitude: float | None
        latitude = self.latitude

        longitude: float | None
        longitude = self.longitude

        coordinate_precision: None | str
        if isinstance(
            self.coordinate_precision, MarketplaceSellerProfileLocationCoordinatePrecisionType1
        ):
            coordinate_precision = self.coordinate_precision.value
        elif isinstance(
            self.coordinate_precision, MarketplaceSellerProfileLocationCoordinatePrecisionType2Type1
        ):
            coordinate_precision = self.coordinate_precision.value
        elif isinstance(
            self.coordinate_precision, MarketplaceSellerProfileLocationCoordinatePrecisionType3Type1
        ):
            coordinate_precision = self.coordinate_precision.value
        else:
            coordinate_precision = self.coordinate_precision

        is_headquarters = self.is_headquarters

        label: None | str | Unset
        if isinstance(self.label, Unset):
            label = UNSET
        else:
            label = self.label

        address_line_1: None | str | Unset
        if isinstance(self.address_line_1, Unset):
            address_line_1 = UNSET
        else:
            address_line_1 = self.address_line_1

        address_line_2: None | str | Unset
        if isinstance(self.address_line_2, Unset):
            address_line_2 = UNSET
        else:
            address_line_2 = self.address_line_2

        locality: None | str | Unset
        if isinstance(self.locality, Unset):
            locality = UNSET
        else:
            locality = self.locality

        administrative_area: None | str | Unset
        if isinstance(self.administrative_area, Unset):
            administrative_area = UNSET
        else:
            administrative_area = self.administrative_area

        postal_code: None | str | Unset
        if isinstance(self.postal_code, Unset):
            postal_code = UNSET
        else:
            postal_code = self.postal_code

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "displayAddress": display_address,
                "countryCode": country_code,
                "latitude": latitude,
                "longitude": longitude,
                "coordinatePrecision": coordinate_precision,
                "isHeadquarters": is_headquarters,
            }
        )
        if label is not UNSET:
            field_dict["label"] = label
        if address_line_1 is not UNSET:
            field_dict["addressLine1"] = address_line_1
        if address_line_2 is not UNSET:
            field_dict["addressLine2"] = address_line_2
        if locality is not UNSET:
            field_dict["locality"] = locality
        if administrative_area is not UNSET:
            field_dict["administrativeArea"] = administrative_area
        if postal_code is not UNSET:
            field_dict["postalCode"] = postal_code

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        display_address = d.pop("displayAddress")

        country_code = d.pop("countryCode")

        def _parse_latitude(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        latitude = _parse_latitude(d.pop("latitude"))

        def _parse_longitude(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        longitude = _parse_longitude(d.pop("longitude"))

        def _parse_coordinate_precision(
            data: object,
        ) -> (
            MarketplaceSellerProfileLocationCoordinatePrecisionType1
            | MarketplaceSellerProfileLocationCoordinatePrecisionType2Type1
            | MarketplaceSellerProfileLocationCoordinatePrecisionType3Type1
            | None
        ):
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                coordinate_precision_type_1 = (
                    MarketplaceSellerProfileLocationCoordinatePrecisionType1(data)
                )

                return coordinate_precision_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                coordinate_precision_type_2_type_1 = (
                    MarketplaceSellerProfileLocationCoordinatePrecisionType2Type1(data)
                )

                return coordinate_precision_type_2_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, str):
                    raise TypeError()
                coordinate_precision_type_3_type_1 = (
                    MarketplaceSellerProfileLocationCoordinatePrecisionType3Type1(data)
                )

                return coordinate_precision_type_3_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(
                MarketplaceSellerProfileLocationCoordinatePrecisionType1
                | MarketplaceSellerProfileLocationCoordinatePrecisionType2Type1
                | MarketplaceSellerProfileLocationCoordinatePrecisionType3Type1
                | None,
                data,
            )

        coordinate_precision = _parse_coordinate_precision(d.pop("coordinatePrecision"))

        is_headquarters = d.pop("isHeadquarters")

        def _parse_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label = _parse_label(d.pop("label", UNSET))

        def _parse_address_line_1(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address_line_1 = _parse_address_line_1(d.pop("addressLine1", UNSET))

        def _parse_address_line_2(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address_line_2 = _parse_address_line_2(d.pop("addressLine2", UNSET))

        def _parse_locality(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        locality = _parse_locality(d.pop("locality", UNSET))

        def _parse_administrative_area(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        administrative_area = _parse_administrative_area(d.pop("administrativeArea", UNSET))

        def _parse_postal_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        postal_code = _parse_postal_code(d.pop("postalCode", UNSET))

        marketplace_seller_profile_location = cls(
            display_address=display_address,
            country_code=country_code,
            latitude=latitude,
            longitude=longitude,
            coordinate_precision=coordinate_precision,
            is_headquarters=is_headquarters,
            label=label,
            address_line_1=address_line_1,
            address_line_2=address_line_2,
            locality=locality,
            administrative_area=administrative_area,
            postal_code=postal_code,
        )

        marketplace_seller_profile_location.additional_properties = d
        return marketplace_seller_profile_location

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
