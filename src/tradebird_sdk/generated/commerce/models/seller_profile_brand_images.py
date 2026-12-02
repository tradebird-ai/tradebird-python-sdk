from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="SellerProfileBrandImages")


@_attrs_define
class SellerProfileBrandImages:
    """Replace the logo and cover selections together. Null removes a selection; omitting this object preserves the current
    logo.

        Attributes:
            logo_media_id (None | UUID):
            cover_media_id (None | UUID):
    """

    logo_media_id: None | UUID
    cover_media_id: None | UUID

    def to_dict(self) -> dict[str, Any]:
        logo_media_id: None | str
        if isinstance(self.logo_media_id, UUID):
            logo_media_id = str(self.logo_media_id)
        else:
            logo_media_id = self.logo_media_id

        cover_media_id: None | str
        if isinstance(self.cover_media_id, UUID):
            cover_media_id = str(self.cover_media_id)
        else:
            cover_media_id = self.cover_media_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "logo_media_id": logo_media_id,
                "cover_media_id": cover_media_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)

        def _parse_logo_media_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                logo_media_id_type_0 = UUID(data)

                return logo_media_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        logo_media_id = _parse_logo_media_id(d.pop("logo_media_id"))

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

        seller_profile_brand_images = cls(
            logo_media_id=logo_media_id,
            cover_media_id=cover_media_id,
        )

        return seller_profile_brand_images
