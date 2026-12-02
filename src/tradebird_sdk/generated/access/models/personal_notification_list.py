from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.personal_notification import PersonalNotification


T = TypeVar("T", bound="PersonalNotificationList")


@_attrs_define
class PersonalNotificationList:
    """
    Attributes:
        data (list[PersonalNotification]):
        unread_count (int):
        next_before (UUID | Unset):
    """

    data: list[PersonalNotification]
    unread_count: int
    next_before: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        unread_count = self.unread_count

        next_before: str | Unset = UNSET
        if not isinstance(self.next_before, Unset):
            next_before = str(self.next_before)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "data": data,
                "unread_count": unread_count,
            }
        )
        if next_before is not UNSET:
            field_dict["next_before"] = next_before

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.personal_notification import PersonalNotification  # noqa: PLC0415

        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = PersonalNotification.from_dict(data_item_data)

            data.append(data_item)

        unread_count = d.pop("unread_count")

        _next_before = d.pop("next_before", UNSET)
        next_before: UUID | Unset
        if isinstance(_next_before, Unset):
            next_before = UNSET
        else:
            next_before = UUID(_next_before)

        personal_notification_list = cls(
            data=data,
            unread_count=unread_count,
            next_before=next_before,
        )

        return personal_notification_list
