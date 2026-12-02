from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.connection_action_definition import ConnectionActionDefinition


T = TypeVar("T", bound="ConnectionActionList")


@_attrs_define
class ConnectionActionList:
    """
    Attributes:
        data (list[ConnectionActionDefinition]):
        next_cursor (str):
    """

    data: list[ConnectionActionDefinition]
    next_cursor: str

    def to_dict(self) -> dict[str, Any]:
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "data": data,
                "next_cursor": next_cursor,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.connection_action_definition import (
            ConnectionActionDefinition,  # noqa: PLC0415
        )

        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = ConnectionActionDefinition.from_dict(data_item_data)

            data.append(data_item)

        next_cursor = d.pop("next_cursor")

        connection_action_list = cls(
            data=data,
            next_cursor=next_cursor,
        )

        return connection_action_list
