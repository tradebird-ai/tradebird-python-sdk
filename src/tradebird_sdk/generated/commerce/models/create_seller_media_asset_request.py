from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.seller_media_kind import SellerMediaKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_seller_media_asset_request_extensions import (
        CreateSellerMediaAssetRequestExtensions,
    )


T = TypeVar("T", bound="CreateSellerMediaAssetRequest")


@_attrs_define
class CreateSellerMediaAssetRequest:
    """
    Attributes:
        media_kind (SellerMediaKind):
        source_url (str):
        public_url (str | Unset):
        filename (str | Unset):
        mime_type (str | Unset):
        byte_size (int | Unset):
        alt_text (str | Unset):
        caption (str | Unset):
        extensions (CreateSellerMediaAssetRequestExtensions | Unset):
    """

    media_kind: SellerMediaKind
    source_url: str
    public_url: str | Unset = UNSET
    filename: str | Unset = UNSET
    mime_type: str | Unset = UNSET
    byte_size: int | Unset = UNSET
    alt_text: str | Unset = UNSET
    caption: str | Unset = UNSET
    extensions: CreateSellerMediaAssetRequestExtensions | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        media_kind = self.media_kind.value

        source_url = self.source_url

        public_url = self.public_url

        filename = self.filename

        mime_type = self.mime_type

        byte_size = self.byte_size

        alt_text = self.alt_text

        caption = self.caption

        extensions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.extensions, Unset):
            extensions = self.extensions.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "media_kind": media_kind,
                "source_url": source_url,
            }
        )
        if public_url is not UNSET:
            field_dict["public_url"] = public_url
        if filename is not UNSET:
            field_dict["filename"] = filename
        if mime_type is not UNSET:
            field_dict["mime_type"] = mime_type
        if byte_size is not UNSET:
            field_dict["byte_size"] = byte_size
        if alt_text is not UNSET:
            field_dict["alt_text"] = alt_text
        if caption is not UNSET:
            field_dict["caption"] = caption
        if extensions is not UNSET:
            field_dict["extensions"] = extensions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_seller_media_asset_request_extensions import (
            CreateSellerMediaAssetRequestExtensions,  # noqa: PLC0415
        )

        d = dict(src_dict)
        media_kind = SellerMediaKind(d.pop("media_kind"))

        source_url = d.pop("source_url")

        public_url = d.pop("public_url", UNSET)

        filename = d.pop("filename", UNSET)

        mime_type = d.pop("mime_type", UNSET)

        byte_size = d.pop("byte_size", UNSET)

        alt_text = d.pop("alt_text", UNSET)

        caption = d.pop("caption", UNSET)

        _extensions = d.pop("extensions", UNSET)
        extensions: CreateSellerMediaAssetRequestExtensions | Unset
        if isinstance(_extensions, Unset):
            extensions = UNSET
        else:
            extensions = CreateSellerMediaAssetRequestExtensions.from_dict(_extensions)

        create_seller_media_asset_request = cls(
            media_kind=media_kind,
            source_url=source_url,
            public_url=public_url,
            filename=filename,
            mime_type=mime_type,
            byte_size=byte_size,
            alt_text=alt_text,
            caption=caption,
            extensions=extensions,
        )

        create_seller_media_asset_request.additional_properties = d
        return create_seller_media_asset_request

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
