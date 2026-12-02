from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="ApproveAgentSharing")


@_attrs_define
class ApproveAgentSharing:
    """
    Attributes:
        session_id (UUID):
        revision_id (UUID):
        item (str): Exact item reference: page/path, media/path, knowledge/binding or tool/key. The server resolves the
            current bytes/schema/source version.
    """

    session_id: UUID
    revision_id: UUID
    item: str

    def to_dict(self) -> dict[str, Any]:
        session_id = str(self.session_id)

        revision_id = str(self.revision_id)

        item = self.item

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "session_id": session_id,
                "revision_id": revision_id,
                "item": item,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        session_id = UUID(d.pop("session_id"))

        revision_id = UUID(d.pop("revision_id"))

        item = d.pop("item")

        approve_agent_sharing = cls(
            session_id=session_id,
            revision_id=revision_id,
            item=item,
        )

        return approve_agent_sharing
