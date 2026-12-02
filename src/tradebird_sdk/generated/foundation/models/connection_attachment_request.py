from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ConnectionAttachmentRequest")


@_attrs_define
class ConnectionAttachmentRequest:
    """
    Attributes:
        message_id (str):
        attachment_id (str):
    """

    message_id: str
    attachment_id: str

    def to_dict(self) -> dict[str, Any]:
        message_id = self.message_id

        attachment_id = self.attachment_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "message_id": message_id,
                "attachment_id": attachment_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        message_id = d.pop("message_id")

        attachment_id = d.pop("attachment_id")

        connection_attachment_request = cls(
            message_id=message_id,
            attachment_id=attachment_id,
        )

        return connection_attachment_request
