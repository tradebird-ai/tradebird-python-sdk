from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.published_seller_media import PublishedSellerMedia
    from ..models.published_seller_profile_area import PublishedSellerProfileArea
    from ..models.seller_profile_brand_images import SellerProfileBrandImages
    from ..models.supplier_public_content import SupplierPublicContent


T = TypeVar("T", bound="SupplierProfilePatch")


@_attrs_define
class SupplierProfilePatch:
    """
    Attributes:
        expected_draft_revision (str):
        display_name (str | Unset):
        tagline (str | Unset):
        description (str | Unset):
        website (str | Unset):
        industries (list[str] | Unset):
        public_content (SupplierPublicContent | Unset):
        capability (PublishedSellerProfileArea | Unset):
        brand_images (SellerProfileBrandImages | Unset): Replace the logo and cover selections together. Null removes a
            selection; omitting this object preserves the current logo.
        media (list[PublishedSellerMedia] | Unset): Add URL-backed images or documents to the private draft. Supplied
            media IDs can be referenced by public_content and cover_media_id; they are mapped to workspace-owned IDs.
        cover_media_id (UUID | Unset):
    """

    expected_draft_revision: str
    display_name: str | Unset = UNSET
    tagline: str | Unset = UNSET
    description: str | Unset = UNSET
    website: str | Unset = UNSET
    industries: list[str] | Unset = UNSET
    public_content: SupplierPublicContent | Unset = UNSET
    capability: PublishedSellerProfileArea | Unset = UNSET
    brand_images: SellerProfileBrandImages | Unset = UNSET
    media: list[PublishedSellerMedia] | Unset = UNSET
    cover_media_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        expected_draft_revision = self.expected_draft_revision

        display_name = self.display_name

        tagline = self.tagline

        description = self.description

        website = self.website

        industries: list[str] | Unset = UNSET
        if not isinstance(self.industries, Unset):
            industries = self.industries

        public_content: dict[str, Any] | Unset = UNSET
        if not isinstance(self.public_content, Unset):
            public_content = self.public_content.to_dict()

        capability: dict[str, Any] | Unset = UNSET
        if not isinstance(self.capability, Unset):
            capability = self.capability.to_dict()

        brand_images: dict[str, Any] | Unset = UNSET
        if not isinstance(self.brand_images, Unset):
            brand_images = self.brand_images.to_dict()

        media: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.media, Unset):
            media = []
            for media_item_data in self.media:
                media_item = media_item_data.to_dict()
                media.append(media_item)

        cover_media_id: str | Unset = UNSET
        if not isinstance(self.cover_media_id, Unset):
            cover_media_id = str(self.cover_media_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "expected_draft_revision": expected_draft_revision,
            }
        )
        if display_name is not UNSET:
            field_dict["display_name"] = display_name
        if tagline is not UNSET:
            field_dict["tagline"] = tagline
        if description is not UNSET:
            field_dict["description"] = description
        if website is not UNSET:
            field_dict["website"] = website
        if industries is not UNSET:
            field_dict["industries"] = industries
        if public_content is not UNSET:
            field_dict["public_content"] = public_content
        if capability is not UNSET:
            field_dict["capability"] = capability
        if brand_images is not UNSET:
            field_dict["brand_images"] = brand_images
        if media is not UNSET:
            field_dict["media"] = media
        if cover_media_id is not UNSET:
            field_dict["cover_media_id"] = cover_media_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.published_seller_media import PublishedSellerMedia  # noqa: PLC0415
        from ..models.published_seller_profile_area import (
            PublishedSellerProfileArea,  # noqa: PLC0415
        )
        from ..models.seller_profile_brand_images import SellerProfileBrandImages  # noqa: PLC0415
        from ..models.supplier_public_content import SupplierPublicContent  # noqa: PLC0415

        d = dict(src_dict)
        expected_draft_revision = d.pop("expected_draft_revision")

        display_name = d.pop("display_name", UNSET)

        tagline = d.pop("tagline", UNSET)

        description = d.pop("description", UNSET)

        website = d.pop("website", UNSET)

        industries = cast(list[str], d.pop("industries", UNSET))

        _public_content = d.pop("public_content", UNSET)
        public_content: SupplierPublicContent | Unset
        if isinstance(_public_content, Unset):
            public_content = UNSET
        else:
            public_content = SupplierPublicContent.from_dict(_public_content)

        _capability = d.pop("capability", UNSET)
        capability: PublishedSellerProfileArea | Unset
        if isinstance(_capability, Unset):
            capability = UNSET
        else:
            capability = PublishedSellerProfileArea.from_dict(_capability)

        _brand_images = d.pop("brand_images", UNSET)
        brand_images: SellerProfileBrandImages | Unset
        if isinstance(_brand_images, Unset):
            brand_images = UNSET
        else:
            brand_images = SellerProfileBrandImages.from_dict(_brand_images)

        _media = d.pop("media", UNSET)
        media: list[PublishedSellerMedia] | Unset = UNSET
        if _media is not UNSET:
            media = []
            for media_item_data in _media:
                media_item = PublishedSellerMedia.from_dict(media_item_data)

                media.append(media_item)

        _cover_media_id = d.pop("cover_media_id", UNSET)
        cover_media_id: UUID | Unset
        if isinstance(_cover_media_id, Unset):
            cover_media_id = UNSET
        else:
            cover_media_id = UUID(_cover_media_id)

        supplier_profile_patch = cls(
            expected_draft_revision=expected_draft_revision,
            display_name=display_name,
            tagline=tagline,
            description=description,
            website=website,
            industries=industries,
            public_content=public_content,
            capability=capability,
            brand_images=brand_images,
            media=media,
            cover_media_id=cover_media_id,
        )

        return supplier_profile_patch
