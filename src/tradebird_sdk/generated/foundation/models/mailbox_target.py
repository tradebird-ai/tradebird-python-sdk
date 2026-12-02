from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.mailbox_target_provider import MailboxTargetProvider

T = TypeVar("T", bound="MailboxTarget")


@_attrs_define
class MailboxTarget:
    """
    Attributes:
        connection_id (UUID):
        address (str):
        folder (str):
        provider (MailboxTargetProvider):
        shared (bool):
    """

    connection_id: UUID
    address: str
    folder: str
    provider: MailboxTargetProvider
    shared: bool

    def to_dict(self) -> dict[str, Any]:
        connection_id = str(self.connection_id)

        address = self.address

        folder = self.folder

        provider = self.provider.value

        shared = self.shared

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "connection_id": connection_id,
                "address": address,
                "folder": folder,
                "provider": provider,
                "shared": shared,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        connection_id = UUID(d.pop("connection_id"))

        address = d.pop("address")

        folder = d.pop("folder")

        provider = MailboxTargetProvider(d.pop("provider"))

        shared = d.pop("shared")

        mailbox_target = cls(
            connection_id=connection_id,
            address=address,
            folder=folder,
            provider=provider,
            shared=shared,
        )

        return mailbox_target
