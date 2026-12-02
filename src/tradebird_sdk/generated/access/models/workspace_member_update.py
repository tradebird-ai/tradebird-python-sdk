from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.workspace_member_update_role import WorkspaceMemberUpdateRole

T = TypeVar("T", bound="WorkspaceMemberUpdate")


@_attrs_define
class WorkspaceMemberUpdate:
    """
    Attributes:
        role (WorkspaceMemberUpdateRole):
    """

    role: WorkspaceMemberUpdateRole

    def to_dict(self) -> dict[str, Any]:
        role = self.role.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "role": role,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        role = WorkspaceMemberUpdateRole(d.pop("role"))

        workspace_member_update = cls(
            role=role,
        )

        return workspace_member_update
