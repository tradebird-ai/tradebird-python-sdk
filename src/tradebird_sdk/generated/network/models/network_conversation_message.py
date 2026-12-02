from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.network_conversation_message_role import NetworkConversationMessageRole

T = TypeVar("T", bound="NetworkConversationMessage")


@_attrs_define
class NetworkConversationMessage:
    """
    Attributes:
        id (UUID):
        role (NetworkConversationMessageRole):
        text (str):
    """

    id: UUID
    role: NetworkConversationMessageRole
    text: str

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        role = self.role.value

        text = self.text

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "role": role,
                "text": text,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        role = NetworkConversationMessageRole(d.pop("role"))

        text = d.pop("text")

        network_conversation_message = cls(
            id=id,
            role=role,
            text=text,
        )

        return network_conversation_message
