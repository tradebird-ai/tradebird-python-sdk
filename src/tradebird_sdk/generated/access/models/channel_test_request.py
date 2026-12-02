from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ChannelTestRequest")


@_attrs_define
class ChannelTestRequest:
    """
    Attributes:
        request_key (str):
        email_only (bool | Unset): Send only to the saved handover email address.
    """

    request_key: str
    email_only: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        request_key = self.request_key

        email_only = self.email_only

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "request_key": request_key,
            }
        )
        if email_only is not UNSET:
            field_dict["email_only"] = email_only

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        request_key = d.pop("request_key")

        email_only = d.pop("email_only", UNSET)

        channel_test_request = cls(
            request_key=request_key,
            email_only=email_only,
        )

        return channel_test_request
