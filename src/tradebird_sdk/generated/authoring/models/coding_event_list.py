from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.coding_event import CodingEvent


T = TypeVar("T", bound="CodingEventList")


@_attrs_define
class CodingEventList:
    """
    Attributes:
        data (list[CodingEvent]):
        cursor (int):
    """

    data: list[CodingEvent]
    cursor: int

    def to_dict(self) -> dict[str, Any]:
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        cursor = self.cursor

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "data": data,
                "cursor": cursor,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.coding_event import CodingEvent  # noqa: PLC0415

        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = CodingEvent.from_dict(data_item_data)

            data.append(data_item)

        cursor = d.pop("cursor")

        coding_event_list = cls(
            data=data,
            cursor=cursor,
        )

        return coding_event_list
