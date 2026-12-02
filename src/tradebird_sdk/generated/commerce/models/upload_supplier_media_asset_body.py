from __future__ import annotations

from collections.abc import Mapping
from io import BytesIO
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .. import types
from ..models.upload_supplier_media_asset_body_media_kind import (
    UploadSupplierMediaAssetBodyMediaKind,
)
from ..types import UNSET, File, Unset

T = TypeVar("T", bound="UploadSupplierMediaAssetBody")


@_attrs_define
class UploadSupplierMediaAssetBody:
    """
    Attributes:
        file (File):
        media_kind (UploadSupplierMediaAssetBodyMediaKind | Unset):
        alt_text (str | Unset):
        caption (str | Unset):
    """

    file: File
    media_kind: UploadSupplierMediaAssetBodyMediaKind | Unset = UNSET
    alt_text: str | Unset = UNSET
    caption: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        file = self.file.to_tuple()

        media_kind: str | Unset = UNSET
        if not isinstance(self.media_kind, Unset):
            media_kind = self.media_kind.value

        alt_text = self.alt_text

        caption = self.caption

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "file": file,
            }
        )
        if media_kind is not UNSET:
            field_dict["media_kind"] = media_kind
        if alt_text is not UNSET:
            field_dict["alt_text"] = alt_text
        if caption is not UNSET:
            field_dict["caption"] = caption

        return field_dict

    def to_multipart(self) -> types.RequestFiles:
        files: types.RequestFiles = []

        files.append(("file", self.file.to_tuple()))

        if not isinstance(self.media_kind, Unset):
            files.append(("media_kind", (None, str(self.media_kind.value).encode(), "text/plain")))

        if not isinstance(self.alt_text, Unset):
            files.append(("alt_text", (None, str(self.alt_text).encode(), "text/plain")))

        if not isinstance(self.caption, Unset):
            files.append(("caption", (None, str(self.caption).encode(), "text/plain")))

        for prop_name, prop in self.additional_properties.items():
            files.append((prop_name, (None, str(prop).encode(), "text/plain")))

        return files

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        file = File(payload=BytesIO(d.pop("file")))

        _media_kind = d.pop("media_kind", UNSET)
        media_kind: UploadSupplierMediaAssetBodyMediaKind | Unset
        if isinstance(_media_kind, Unset):
            media_kind = UNSET
        else:
            media_kind = UploadSupplierMediaAssetBodyMediaKind(_media_kind)

        alt_text = d.pop("alt_text", UNSET)

        caption = d.pop("caption", UNSET)

        upload_supplier_media_asset_body = cls(
            file=file,
            media_kind=media_kind,
            alt_text=alt_text,
            caption=caption,
        )

        upload_supplier_media_asset_body.additional_properties = d
        return upload_supplier_media_asset_body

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
