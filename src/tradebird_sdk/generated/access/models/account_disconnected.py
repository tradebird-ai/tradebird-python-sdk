from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="AccountDisconnected")


@_attrs_define
class AccountDisconnected:
    """
    Attributes:
        disconnected (bool):
    """

    disconnected: bool

    def to_dict(self) -> dict[str, Any]:
        disconnected = self.disconnected

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "disconnected": disconnected,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        disconnected = d.pop("disconnected")

        account_disconnected = cls(
            disconnected=disconnected,
        )

        return account_disconnected
