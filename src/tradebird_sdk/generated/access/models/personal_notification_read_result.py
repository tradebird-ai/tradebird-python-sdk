from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="PersonalNotificationReadResult")


@_attrs_define
class PersonalNotificationReadResult:
    """
    Attributes:
        updated_count (int):
    """

    updated_count: int

    def to_dict(self) -> dict[str, Any]:
        updated_count = self.updated_count

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "updated_count": updated_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        updated_count = d.pop("updated_count")

        personal_notification_read_result = cls(
            updated_count=updated_count,
        )

        return personal_notification_read_result
