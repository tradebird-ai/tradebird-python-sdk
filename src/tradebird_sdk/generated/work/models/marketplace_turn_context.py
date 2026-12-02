from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.marketplace_link import MarketplaceLink


T = TypeVar("T", bound="MarketplaceTurnContext")


@_attrs_define
class MarketplaceTurnContext:
    """
    Attributes:
        explicit (list[MarketplaceLink]):
        current_page (MarketplaceLink | Unset):
    """

    explicit: list[MarketplaceLink]
    current_page: MarketplaceLink | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        explicit = []
        for explicit_item_data in self.explicit:
            explicit_item = explicit_item_data.to_dict()
            explicit.append(explicit_item)

        current_page: dict[str, Any] | Unset = UNSET
        if not isinstance(self.current_page, Unset):
            current_page = self.current_page.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "explicit": explicit,
            }
        )
        if current_page is not UNSET:
            field_dict["current_page"] = current_page

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_link import MarketplaceLink  # noqa: PLC0415

        d = dict(src_dict)
        explicit = []
        _explicit = d.pop("explicit")
        for explicit_item_data in _explicit:
            explicit_item = MarketplaceLink.from_dict(explicit_item_data)

            explicit.append(explicit_item)

        _current_page = d.pop("current_page", UNSET)
        current_page: MarketplaceLink | Unset
        if isinstance(_current_page, Unset):
            current_page = UNSET
        else:
            current_page = MarketplaceLink.from_dict(_current_page)

        marketplace_turn_context = cls(
            explicit=explicit,
            current_page=current_page,
        )

        return marketplace_turn_context
