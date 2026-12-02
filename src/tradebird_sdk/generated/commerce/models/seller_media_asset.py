from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.seller_media_asset_object import SellerMediaAssetObject
from ..models.seller_media_kind import SellerMediaKind
from ..models.seller_media_source_kind import SellerMediaSourceKind
from ..models.seller_profile_publish_state import SellerProfilePublishState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.seller_media_asset_extensions import SellerMediaAssetExtensions


T = TypeVar("T", bound="SellerMediaAsset")


@_attrs_define
class SellerMediaAsset:
    """
    Attributes:
        object_ (SellerMediaAssetObject):
        id (UUID):
        media_kind (SellerMediaKind):
        source_kind (SellerMediaSourceKind):
        source_url (str):
        public_url (str):
        url (str): Best URL for the current viewer. Authenticated workspace responses may return an authenticated file
            route for uploaded media.
        filename (str):
        mime_type (str):
        alt_text (str):
        caption (str):
        publish_state (SellerProfilePublishState):
        extensions (SellerMediaAssetExtensions):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        published_url (None | str | Unset):
        byte_size (int | None | Unset):
    """

    object_: SellerMediaAssetObject
    id: UUID
    media_kind: SellerMediaKind
    source_kind: SellerMediaSourceKind
    source_url: str
    public_url: str
    url: str
    filename: str
    mime_type: str
    alt_text: str
    caption: str
    publish_state: SellerProfilePublishState
    extensions: SellerMediaAssetExtensions
    created_at: datetime.datetime
    updated_at: datetime.datetime
    published_url: None | str | Unset = UNSET
    byte_size: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        media_kind = self.media_kind.value

        source_kind = self.source_kind.value

        source_url = self.source_url

        public_url = self.public_url

        url = self.url

        filename = self.filename

        mime_type = self.mime_type

        alt_text = self.alt_text

        caption = self.caption

        publish_state = self.publish_state.value

        extensions = self.extensions.to_dict()

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        published_url: None | str | Unset
        if isinstance(self.published_url, Unset):
            published_url = UNSET
        else:
            published_url = self.published_url

        byte_size: int | None | Unset
        if isinstance(self.byte_size, Unset):
            byte_size = UNSET
        else:
            byte_size = self.byte_size

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "media_kind": media_kind,
                "source_kind": source_kind,
                "source_url": source_url,
                "public_url": public_url,
                "url": url,
                "filename": filename,
                "mime_type": mime_type,
                "alt_text": alt_text,
                "caption": caption,
                "publish_state": publish_state,
                "extensions": extensions,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if published_url is not UNSET:
            field_dict["published_url"] = published_url
        if byte_size is not UNSET:
            field_dict["byte_size"] = byte_size

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.seller_media_asset_extensions import (
            SellerMediaAssetExtensions,  # noqa: PLC0415
        )

        d = dict(src_dict)
        object_ = SellerMediaAssetObject(d.pop("object"))

        id = UUID(d.pop("id"))

        media_kind = SellerMediaKind(d.pop("media_kind"))

        source_kind = SellerMediaSourceKind(d.pop("source_kind"))

        source_url = d.pop("source_url")

        public_url = d.pop("public_url")

        url = d.pop("url")

        filename = d.pop("filename")

        mime_type = d.pop("mime_type")

        alt_text = d.pop("alt_text")

        caption = d.pop("caption")

        publish_state = SellerProfilePublishState(d.pop("publish_state"))

        extensions = SellerMediaAssetExtensions.from_dict(d.pop("extensions"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_published_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        published_url = _parse_published_url(d.pop("published_url", UNSET))

        def _parse_byte_size(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        byte_size = _parse_byte_size(d.pop("byte_size", UNSET))

        seller_media_asset = cls(
            object_=object_,
            id=id,
            media_kind=media_kind,
            source_kind=source_kind,
            source_url=source_url,
            public_url=public_url,
            url=url,
            filename=filename,
            mime_type=mime_type,
            alt_text=alt_text,
            caption=caption,
            publish_state=publish_state,
            extensions=extensions,
            created_at=created_at,
            updated_at=updated_at,
            published_url=published_url,
            byte_size=byte_size,
        )

        seller_media_asset.additional_properties = d
        return seller_media_asset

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
