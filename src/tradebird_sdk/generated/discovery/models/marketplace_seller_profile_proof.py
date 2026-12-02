from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.marketplace_seller_profile_proof_kind import MarketplaceSellerProfileProofKind

if TYPE_CHECKING:
    from ..models.marketplace_seller_profile_media_item import MarketplaceSellerProfileMediaItem
    from ..models.marketplace_seller_profile_proof_related_listing import (
        MarketplaceSellerProfileProofRelatedListing,
    )


T = TypeVar("T", bound="MarketplaceSellerProfileProof")


@_attrs_define
class MarketplaceSellerProfileProof:
    """
    Attributes:
        kind (MarketplaceSellerProfileProofKind):
        label (str):
        detail (None | str):
        scope (None | str):
        customer_name (None | str):
        public_url (None | str):
        media (MarketplaceSellerProfileMediaItem | None):
        related_listing (MarketplaceSellerProfileProofRelatedListing | None):
    """

    kind: MarketplaceSellerProfileProofKind
    label: str
    detail: None | str
    scope: None | str
    customer_name: None | str
    public_url: None | str
    media: MarketplaceSellerProfileMediaItem | None
    related_listing: MarketplaceSellerProfileProofRelatedListing | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.marketplace_seller_profile_media_item import (
            MarketplaceSellerProfileMediaItem,  # noqa: PLC0415
        )
        from ..models.marketplace_seller_profile_proof_related_listing import (
            MarketplaceSellerProfileProofRelatedListing,  # noqa: PLC0415
        )

        kind = self.kind.value

        label = self.label

        detail: None | str
        detail = self.detail

        scope: None | str
        scope = self.scope

        customer_name: None | str
        customer_name = self.customer_name

        public_url: None | str
        public_url = self.public_url

        media: dict[str, Any] | None
        if isinstance(self.media, MarketplaceSellerProfileMediaItem):
            media = self.media.to_dict()
        else:
            media = self.media

        related_listing: dict[str, Any] | None
        if isinstance(self.related_listing, MarketplaceSellerProfileProofRelatedListing):
            related_listing = self.related_listing.to_dict()
        else:
            related_listing = self.related_listing

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "label": label,
                "detail": detail,
                "scope": scope,
                "customerName": customer_name,
                "publicUrl": public_url,
                "media": media,
                "relatedListing": related_listing,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_seller_profile_media_item import (
            MarketplaceSellerProfileMediaItem,  # noqa: PLC0415
        )
        from ..models.marketplace_seller_profile_proof_related_listing import (
            MarketplaceSellerProfileProofRelatedListing,  # noqa: PLC0415
        )

        d = dict(src_dict)
        kind = MarketplaceSellerProfileProofKind(d.pop("kind"))

        label = d.pop("label")

        def _parse_detail(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        detail = _parse_detail(d.pop("detail"))

        def _parse_scope(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        scope = _parse_scope(d.pop("scope"))

        def _parse_customer_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        customer_name = _parse_customer_name(d.pop("customerName"))

        def _parse_public_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        public_url = _parse_public_url(d.pop("publicUrl"))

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

        def _parse_related_listing(
            data: object,
        ) -> MarketplaceSellerProfileProofRelatedListing | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                related_listing_type_0 = MarketplaceSellerProfileProofRelatedListing.from_dict(data)

                return related_listing_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketplaceSellerProfileProofRelatedListing | None, data)

        related_listing = _parse_related_listing(d.pop("relatedListing"))

        marketplace_seller_profile_proof = cls(
            kind=kind,
            label=label,
            detail=detail,
            scope=scope,
            customer_name=customer_name,
            public_url=public_url,
            media=media,
            related_listing=related_listing,
        )

        marketplace_seller_profile_proof.additional_properties = d
        return marketplace_seller_profile_proof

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
