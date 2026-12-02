from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.marketplace_visual_kind import MarketplaceVisualKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketplaceVisual")


@_attrs_define
class MarketplaceVisual:
    """
    Attributes:
        kind (MarketplaceVisualKind):
        url (str):
        width (int):
        height (int):
        alt (str):
        source_url (str):
        dominant_color (str | Unset):
        blur_placeholder (str | Unset):
    """

    kind: MarketplaceVisualKind
    url: str
    width: int
    height: int
    alt: str
    source_url: str
    dominant_color: str | Unset = UNSET
    blur_placeholder: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        url = self.url

        width = self.width

        height = self.height

        alt = self.alt

        source_url = self.source_url

        dominant_color = self.dominant_color

        blur_placeholder = self.blur_placeholder

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "url": url,
                "width": width,
                "height": height,
                "alt": alt,
                "sourceUrl": source_url,
            }
        )
        if dominant_color is not UNSET:
            field_dict["dominantColor"] = dominant_color
        if blur_placeholder is not UNSET:
            field_dict["blurPlaceholder"] = blur_placeholder

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = MarketplaceVisualKind(d.pop("kind"))

        url = d.pop("url")

        width = d.pop("width")

        height = d.pop("height")

        alt = d.pop("alt")

        source_url = d.pop("sourceUrl")

        dominant_color = d.pop("dominantColor", UNSET)

        blur_placeholder = d.pop("blurPlaceholder", UNSET)

        marketplace_visual = cls(
            kind=kind,
            url=url,
            width=width,
            height=height,
            alt=alt,
            source_url=source_url,
            dominant_color=dominant_color,
            blur_placeholder=blur_placeholder,
        )

        marketplace_visual.additional_properties = d
        return marketplace_visual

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
