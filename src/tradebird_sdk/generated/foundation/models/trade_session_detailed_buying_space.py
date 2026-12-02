from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.buying_space_brief import BuyingSpaceBrief


T = TypeVar("T", bound="TradeSessionDetailedBuyingSpace")


@_attrs_define
class TradeSessionDetailedBuyingSpace:
    """
    Attributes:
        id (UUID):
        title (str): Buyer-private workspace title. Empty for supplier callers.
        brief (BuyingSpaceBrief):
    """

    id: UUID
    title: str
    brief: BuyingSpaceBrief
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        title = self.title

        brief = self.brief.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "title": title,
                "brief": brief,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.buying_space_brief import BuyingSpaceBrief  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        title = d.pop("title")

        brief = BuyingSpaceBrief.from_dict(d.pop("brief"))

        trade_session_detailed_buying_space = cls(
            id=id,
            title=title,
            brief=brief,
        )

        trade_session_detailed_buying_space.additional_properties = d
        return trade_session_detailed_buying_space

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
