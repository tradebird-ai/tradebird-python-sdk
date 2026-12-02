from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.marketplace_link_kind import MarketplaceLinkKind

T = TypeVar("T", bound="MarketplaceLink")


@_attrs_define
class MarketplaceLink:
    """
    Attributes:
        kind (MarketplaceLinkKind):
        href (str): Same-origin relative marketplace URL, including any send-time query state.
    """

    kind: MarketplaceLinkKind
    href: str

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        href = self.href

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "href": href,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = MarketplaceLinkKind(d.pop("kind"))

        href = d.pop("href")

        marketplace_link = cls(
            kind=kind,
            href=href,
        )

        return marketplace_link
