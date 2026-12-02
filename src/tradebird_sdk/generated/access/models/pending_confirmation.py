from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.pending_confirmation_arguments import PendingConfirmationArguments


T = TypeVar("T", bound="PendingConfirmation")


@_attrs_define
class PendingConfirmation:
    """
    Attributes:
        tool_call_id (str):
        tool_name (str):
        arguments (PendingConfirmationArguments):
        preview (str):
        message_id (UUID):
        created_at (datetime.datetime):
    """

    tool_call_id: str
    tool_name: str
    arguments: PendingConfirmationArguments
    preview: str
    message_id: UUID
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tool_call_id = self.tool_call_id

        tool_name = self.tool_name

        arguments = self.arguments.to_dict()

        preview = self.preview

        message_id = str(self.message_id)

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "tool_call_id": tool_call_id,
                "tool_name": tool_name,
                "arguments": arguments,
                "preview": preview,
                "message_id": message_id,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.pending_confirmation_arguments import (
            PendingConfirmationArguments,  # noqa: PLC0415
        )

        d = dict(src_dict)
        tool_call_id = d.pop("tool_call_id")

        tool_name = d.pop("tool_name")

        arguments = PendingConfirmationArguments.from_dict(d.pop("arguments"))

        preview = d.pop("preview")

        message_id = UUID(d.pop("message_id"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        pending_confirmation = cls(
            tool_call_id=tool_call_id,
            tool_name=tool_name,
            arguments=arguments,
            preview=preview,
            message_id=message_id,
            created_at=created_at,
        )

        pending_confirmation.additional_properties = d
        return pending_confirmation

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
