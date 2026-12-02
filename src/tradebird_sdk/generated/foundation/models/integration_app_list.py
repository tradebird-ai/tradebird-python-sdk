from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.integration_app import IntegrationApp


T = TypeVar("T", bound="IntegrationAppList")


@_attrs_define
class IntegrationAppList:
    """
    Attributes:
        enabled (bool):
        data (list[IntegrationApp]):
        next_cursor (str | Unset):
    """

    enabled: bool
    data: list[IntegrationApp]
    next_cursor: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        enabled = self.enabled

        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        next_cursor = self.next_cursor

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "enabled": enabled,
                "data": data,
            }
        )
        if next_cursor is not UNSET:
            field_dict["next_cursor"] = next_cursor

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.integration_app import IntegrationApp  # noqa: PLC0415

        d = dict(src_dict)
        enabled = d.pop("enabled")

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = IntegrationApp.from_dict(data_item_data)

            data.append(data_item)

        next_cursor = d.pop("next_cursor", UNSET)

        integration_app_list = cls(
            enabled=enabled,
            data=data,
            next_cursor=next_cursor,
        )

        return integration_app_list
