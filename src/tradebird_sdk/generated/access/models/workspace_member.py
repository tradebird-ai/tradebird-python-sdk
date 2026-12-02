from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.workspace_member_role import WorkspaceMemberRole

T = TypeVar("T", bound="WorkspaceMember")


@_attrs_define
class WorkspaceMember:
    """
    Attributes:
        user_id (UUID):
        email (str):
        display_name (str):
        role (WorkspaceMemberRole):
        joined_at (datetime.datetime):
    """

    user_id: UUID
    email: str
    display_name: str
    role: WorkspaceMemberRole
    joined_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        user_id = str(self.user_id)

        email = self.email

        display_name = self.display_name

        role = self.role.value

        joined_at = self.joined_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "user_id": user_id,
                "email": email,
                "display_name": display_name,
                "role": role,
                "joined_at": joined_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        user_id = UUID(d.pop("user_id"))

        email = d.pop("email")

        display_name = d.pop("display_name")

        role = WorkspaceMemberRole(d.pop("role"))

        joined_at = datetime.datetime.fromisoformat(d.pop("joined_at"))

        workspace_member = cls(
            user_id=user_id,
            email=email,
            display_name=display_name,
            role=role,
            joined_at=joined_at,
        )

        return workspace_member
