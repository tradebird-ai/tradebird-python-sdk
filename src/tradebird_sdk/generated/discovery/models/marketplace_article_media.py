from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.marketplace_article_media_role import MarketplaceArticleMediaRole

T = TypeVar("T", bound="MarketplaceArticleMedia")


@_attrs_define
class MarketplaceArticleMedia:
    """
    Attributes:
        id (UUID):
        role (MarketplaceArticleMediaRole):
        url (str):
        width (int):
        height (int):
        alt (str):
        caption (None | str):
        credit_text (None | str):
        credit_url (None | str):
    """

    id: UUID
    role: MarketplaceArticleMediaRole
    url: str
    width: int
    height: int
    alt: str
    caption: None | str
    credit_text: None | str
    credit_url: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        role = self.role.value

        url = self.url

        width = self.width

        height = self.height

        alt = self.alt

        caption: None | str
        caption = self.caption

        credit_text: None | str
        credit_text = self.credit_text

        credit_url: None | str
        credit_url = self.credit_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "role": role,
                "url": url,
                "width": width,
                "height": height,
                "alt": alt,
                "caption": caption,
                "creditText": credit_text,
                "creditUrl": credit_url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        role = MarketplaceArticleMediaRole(d.pop("role"))

        url = d.pop("url")

        width = d.pop("width")

        height = d.pop("height")

        alt = d.pop("alt")

        def _parse_caption(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        caption = _parse_caption(d.pop("caption"))

        def _parse_credit_text(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        credit_text = _parse_credit_text(d.pop("creditText"))

        def _parse_credit_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        credit_url = _parse_credit_url(d.pop("creditUrl"))

        marketplace_article_media = cls(
            id=id,
            role=role,
            url=url,
            width=width,
            height=height,
            alt=alt,
            caption=caption,
            credit_text=credit_text,
            credit_url=credit_url,
        )

        marketplace_article_media.additional_properties = d
        return marketplace_article_media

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
