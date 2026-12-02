from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.sandbox_member_access_role import SandboxMemberAccessRole

T = TypeVar("T", bound="SandboxMemberAccess")


@_attrs_define
class SandboxMemberAccess:
    """
    Attributes:
        sandbox_id (UUID):
        email (str):
        role (SandboxMemberAccessRole):
    """

    sandbox_id: UUID
    email: str
    role: SandboxMemberAccessRole

    def to_dict(self) -> dict[str, Any]:
        sandbox_id = str(self.sandbox_id)

        email = self.email

        role = self.role.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "sandbox_id": sandbox_id,
                "email": email,
                "role": role,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        sandbox_id = UUID(d.pop("sandbox_id"))

        email = d.pop("email")

        role = SandboxMemberAccessRole(d.pop("role"))

        sandbox_member_access = cls(
            sandbox_id=sandbox_id,
            email=email,
            role=role,
        )

        return sandbox_member_access
