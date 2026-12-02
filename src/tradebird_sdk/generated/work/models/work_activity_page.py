from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.work_activity_entry import WorkActivityEntry


T = TypeVar("T", bound="WorkActivityPage")


@_attrs_define
class WorkActivityPage:
    """
    Attributes:
        data (list[WorkActivityEntry]):
        last_sequence (int):
        has_more (bool):
        next_cursor (str | Unset):
    """

    data: list[WorkActivityEntry]
    last_sequence: int
    has_more: bool
    next_cursor: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        last_sequence = self.last_sequence

        has_more = self.has_more

        next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "data": data,
                "last_sequence": last_sequence,
                "has_more": has_more,
            }
        )
        if next_cursor is not UNSET:
            field_dict["next_cursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.work_activity_entry import WorkActivityEntry  # noqa: PLC0415

        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = WorkActivityEntry.from_dict(data_item_data)

            data.append(data_item)

        last_sequence = d.pop("last_sequence")

        has_more = d.pop("has_more")

        next_cursor = d.pop("next_cursor", UNSET)

        work_activity_page = cls(
            data=data,
            last_sequence=last_sequence,
            has_more=has_more,
            next_cursor=next_cursor,
        )

        return work_activity_page
