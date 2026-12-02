from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PublishedSellerMedia")


@_attrs_define
class PublishedSellerMedia:
    """
    Attributes:
        id (UUID):
        media_kind (str):
        source_kind (str):
        url (str):
        source_url (str | Unset):
        filename (str | Unset):
        mime_type (str | Unset):
        byte_size (int | Unset):
        alt_text (str | Unset):
        caption (str | Unset):
    """

    id: UUID
    media_kind: str
    source_kind: str
    url: str
    source_url: str | Unset = UNSET
    filename: str | Unset = UNSET
    mime_type: str | Unset = UNSET
    byte_size: int | Unset = UNSET
    alt_text: str | Unset = UNSET
    caption: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        media_kind = self.media_kind

        source_kind = self.source_kind

        url = self.url

        source_url = self.source_url

        filename = self.filename

        mime_type = self.mime_type

        byte_size = self.byte_size

        alt_text = self.alt_text

        caption = self.caption

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "media_kind": media_kind,
                "source_kind": source_kind,
                "url": url,
            }
        )
        if source_url is not UNSET:
            field_dict["source_url"] = source_url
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

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        media_kind = d.pop("media_kind")

        source_kind = d.pop("source_kind")

        url = d.pop("url")

        source_url = d.pop("source_url", UNSET)

        filename = d.pop("filename", UNSET)

        mime_type = d.pop("mime_type", UNSET)

        byte_size = d.pop("byte_size", UNSET)

        alt_text = d.pop("alt_text", UNSET)

        caption = d.pop("caption", UNSET)

        published_seller_media = cls(
            id=id,
            media_kind=media_kind,
            source_kind=source_kind,
            url=url,
            source_url=source_url,
            filename=filename,
            mime_type=mime_type,
            byte_size=byte_size,
            alt_text=alt_text,
            caption=caption,
        )

        published_seller_media.additional_properties = d
        return published_seller_media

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
