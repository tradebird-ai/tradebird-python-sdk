from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="NetworkConversationLookup")


@_attrs_define
class NetworkConversationLookup:
    """
    Attributes:
        company_slug (str):
        conversation_id (UUID):
        context_token (str):
        after_id (UUID | Unset):
    """

    company_slug: str
    conversation_id: UUID
    context_token: str
    after_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        company_slug = self.company_slug

        conversation_id = str(self.conversation_id)

        context_token = self.context_token

        after_id: str | Unset = UNSET
        if not isinstance(self.after_id, Unset):
            after_id = str(self.after_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "company_slug": company_slug,
                "conversation_id": conversation_id,
                "context_token": context_token,
            }
        )
        if after_id is not UNSET:
            field_dict["after_id"] = after_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        company_slug = d.pop("company_slug")

        conversation_id = UUID(d.pop("conversation_id"))

        context_token = d.pop("context_token")

        _after_id = d.pop("after_id", UNSET)
        after_id: UUID | Unset
        if isinstance(_after_id, Unset):
            after_id = UNSET
        else:
            after_id = UUID(_after_id)

        network_conversation_lookup = cls(
            company_slug=company_slug,
            conversation_id=conversation_id,
            context_token=context_token,
            after_id=after_id,
        )

        return network_conversation_lookup
