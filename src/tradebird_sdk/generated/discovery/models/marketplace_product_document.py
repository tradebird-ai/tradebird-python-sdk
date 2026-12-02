from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.marketplace_product_document_scope import MarketplaceProductDocumentScope
from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketplaceProductDocument")


@_attrs_define
class MarketplaceProductDocument:
    """
    Attributes:
        id (UUID):
        title (str):
        url (str):
        mime_type (str):
        format_ (str):
        scope (MarketplaceProductDocumentScope):
        variant_id (None | UUID):
        byte_size (int | Unset):
    """

    id: UUID
    title: str
    url: str
    mime_type: str
    format_: str
    scope: MarketplaceProductDocumentScope
    variant_id: None | UUID
    byte_size: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        title = self.title

        url = self.url

        mime_type = self.mime_type

        format_ = self.format_

        scope = self.scope.value

        variant_id: None | str
        if isinstance(self.variant_id, UUID):
            variant_id = str(self.variant_id)
        else:
            variant_id = self.variant_id

        byte_size = self.byte_size

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "title": title,
                "url": url,
                "mimeType": mime_type,
                "format": format_,
                "scope": scope,
                "variantId": variant_id,
            }
        )
        if byte_size is not UNSET:
            field_dict["byteSize"] = byte_size

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        title = d.pop("title")

        url = d.pop("url")

        mime_type = d.pop("mimeType")

        format_ = d.pop("format")

        scope = MarketplaceProductDocumentScope(d.pop("scope"))

        def _parse_variant_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                variant_id_type_0 = UUID(data)

                return variant_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        variant_id = _parse_variant_id(d.pop("variantId"))

        byte_size = d.pop("byteSize", UNSET)

        marketplace_product_document = cls(
            id=id,
            title=title,
            url=url,
            mime_type=mime_type,
            format_=format_,
            scope=scope,
            variant_id=variant_id,
            byte_size=byte_size,
        )

        marketplace_product_document.additional_properties = d
        return marketplace_product_document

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
