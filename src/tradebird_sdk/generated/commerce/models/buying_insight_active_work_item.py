from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.buying_space_status import BuyingSpaceStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="BuyingInsightActiveWorkItem")


@_attrs_define
class BuyingInsightActiveWorkItem:
    """
    Attributes:
        buying_space_id (UUID):
        title (str):
        status (BuyingSpaceStatus):
        last_activity_at (datetime.datetime):
        seller_count (int):
        contacted_seller_count (int):
        waiting_seller_count (int):
        replied_seller_count (int):
        needs_buyer_count (int):
        next_action (None | str | Unset):
    """

    buying_space_id: UUID
    title: str
    status: BuyingSpaceStatus
    last_activity_at: datetime.datetime
    seller_count: int
    contacted_seller_count: int
    waiting_seller_count: int
    replied_seller_count: int
    needs_buyer_count: int
    next_action: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        buying_space_id = str(self.buying_space_id)

        title = self.title

        status = self.status.value

        last_activity_at = self.last_activity_at.isoformat()

        seller_count = self.seller_count

        contacted_seller_count = self.contacted_seller_count

        waiting_seller_count = self.waiting_seller_count

        replied_seller_count = self.replied_seller_count

        needs_buyer_count = self.needs_buyer_count

        next_action: None | str | Unset
        if isinstance(self.next_action, Unset):
            next_action = UNSET
        else:
            next_action = self.next_action

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "buying_space_id": buying_space_id,
                "title": title,
                "status": status,
                "last_activity_at": last_activity_at,
                "seller_count": seller_count,
                "contacted_seller_count": contacted_seller_count,
                "waiting_seller_count": waiting_seller_count,
                "replied_seller_count": replied_seller_count,
                "needs_buyer_count": needs_buyer_count,
            }
        )
        if next_action is not UNSET:
            field_dict["next_action"] = next_action

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        buying_space_id = UUID(d.pop("buying_space_id"))

        title = d.pop("title")

        status = BuyingSpaceStatus(d.pop("status"))

        last_activity_at = datetime.datetime.fromisoformat(d.pop("last_activity_at"))

        seller_count = d.pop("seller_count")

        contacted_seller_count = d.pop("contacted_seller_count")

        waiting_seller_count = d.pop("waiting_seller_count")

        replied_seller_count = d.pop("replied_seller_count")

        needs_buyer_count = d.pop("needs_buyer_count")

        def _parse_next_action(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_action = _parse_next_action(d.pop("next_action", UNSET))

        buying_insight_active_work_item = cls(
            buying_space_id=buying_space_id,
            title=title,
            status=status,
            last_activity_at=last_activity_at,
            seller_count=seller_count,
            contacted_seller_count=contacted_seller_count,
            waiting_seller_count=waiting_seller_count,
            replied_seller_count=replied_seller_count,
            needs_buyer_count=needs_buyer_count,
            next_action=next_action,
        )

        buying_insight_active_work_item.additional_properties = d
        return buying_insight_active_work_item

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
