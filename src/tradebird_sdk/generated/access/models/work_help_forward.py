from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="WorkHelpForward")


@_attrs_define
class WorkHelpForward:
    """
    Attributes:
        recipient_user_id (UUID):
        request_key (str):
    """

    recipient_user_id: UUID
    request_key: str

    def to_dict(self) -> dict[str, Any]:
        recipient_user_id = str(self.recipient_user_id)

        request_key = self.request_key

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "recipient_user_id": recipient_user_id,
                "request_key": request_key,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        recipient_user_id = UUID(d.pop("recipient_user_id"))

        request_key = d.pop("request_key")

        work_help_forward = cls(
            recipient_user_id=recipient_user_id,
            request_key=request_key,
        )

        return work_help_forward
