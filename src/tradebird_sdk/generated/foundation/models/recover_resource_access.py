from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="RecoverResourceAccess")


@_attrs_define
class RecoverResourceAccess:
    """
    Attributes:
        manager_user_id (UUID):
    """

    manager_user_id: UUID

    def to_dict(self) -> dict[str, Any]:
        manager_user_id = str(self.manager_user_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "manager_user_id": manager_user_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        manager_user_id = UUID(d.pop("manager_user_id"))

        recover_resource_access = cls(
            manager_user_id=manager_user_id,
        )

        return recover_resource_access
