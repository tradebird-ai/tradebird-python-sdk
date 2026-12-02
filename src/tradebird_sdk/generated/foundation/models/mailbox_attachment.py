from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="MailboxAttachment")


@_attrs_define
class MailboxAttachment:
    """
    Attributes:
        name (str):
        content_type (str):
        size (int):
    """

    name: str
    content_type: str
    size: int

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        content_type = self.content_type

        size = self.size

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "content_type": content_type,
                "size": size,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        content_type = d.pop("content_type")

        size = d.pop("size")

        mailbox_attachment = cls(
            name=name,
            content_type=content_type,
            size=size,
        )

        return mailbox_attachment
