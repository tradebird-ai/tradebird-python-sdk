from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="CustomerConversation")


@_attrs_define
class CustomerConversation:
    """
    Attributes:
        session_id (UUID):
        title (str):
        updated_at (datetime.datetime):
    """

    session_id: UUID
    title: str
    updated_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        session_id = str(self.session_id)

        title = self.title

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "session_id": session_id,
                "title": title,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        session_id = UUID(d.pop("session_id"))

        title = d.pop("title")

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        customer_conversation = cls(
            session_id=session_id,
            title=title,
            updated_at=updated_at,
        )

        return customer_conversation
