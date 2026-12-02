from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="PreparedSupplierAgent")


@_attrs_define
class PreparedSupplierAgent:
    """
    Attributes:
        agent_id (UUID):
        draft_edit_token (UUID):
        edit_url (str):
    """

    agent_id: UUID
    draft_edit_token: UUID
    edit_url: str

    def to_dict(self) -> dict[str, Any]:
        agent_id = str(self.agent_id)

        draft_edit_token = str(self.draft_edit_token)

        edit_url = self.edit_url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agent_id": agent_id,
                "draft_edit_token": draft_edit_token,
                "edit_url": edit_url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        agent_id = UUID(d.pop("agent_id"))

        draft_edit_token = UUID(d.pop("draft_edit_token"))

        edit_url = d.pop("edit_url")

        prepared_supplier_agent = cls(
            agent_id=agent_id,
            draft_edit_token=draft_edit_token,
            edit_url=edit_url,
        )

        return prepared_supplier_agent
