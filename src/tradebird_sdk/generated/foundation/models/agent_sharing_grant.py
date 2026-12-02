from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="AgentSharingGrant")


@_attrs_define
class AgentSharingGrant:
    """
    Attributes:
        id (UUID):
        agent_id (UUID):
        session_id (UUID):
        item (str):
        content_hash (str):
        approved_by (UUID):
        created_at (datetime.datetime):
        revoked (bool):
    """

    id: UUID
    agent_id: UUID
    session_id: UUID
    item: str
    content_hash: str
    approved_by: UUID
    created_at: datetime.datetime
    revoked: bool

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        agent_id = str(self.agent_id)

        session_id = str(self.session_id)

        item = self.item

        content_hash = self.content_hash

        approved_by = str(self.approved_by)

        created_at = self.created_at.isoformat()

        revoked = self.revoked

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "agent_id": agent_id,
                "session_id": session_id,
                "item": item,
                "content_hash": content_hash,
                "approved_by": approved_by,
                "created_at": created_at,
                "revoked": revoked,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        agent_id = UUID(d.pop("agent_id"))

        session_id = UUID(d.pop("session_id"))

        item = d.pop("item")

        content_hash = d.pop("content_hash")

        approved_by = UUID(d.pop("approved_by"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        revoked = d.pop("revoked")

        agent_sharing_grant = cls(
            id=id,
            agent_id=agent_id,
            session_id=session_id,
            item=item,
            content_hash=content_hash,
            approved_by=approved_by,
            created_at=created_at,
            revoked=revoked,
        )

        return agent_sharing_grant
