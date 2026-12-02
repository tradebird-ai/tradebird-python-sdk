from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="SaveAccessGroup")


@_attrs_define
class SaveAccessGroup:
    """
    Attributes:
        name (str):
        members (list[UUID]):
        manager_user_id (UUID | Unset):
    """

    name: str
    members: list[UUID]
    manager_user_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        members = []
        for members_item_data in self.members:
            members_item = str(members_item_data)
            members.append(members_item)

        manager_user_id: str | Unset = UNSET
        if not isinstance(self.manager_user_id, Unset):
            manager_user_id = str(self.manager_user_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "members": members,
            }
        )
        if manager_user_id is not UNSET:
            field_dict["manager_user_id"] = manager_user_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        members = []
        _members = d.pop("members")
        for members_item_data in _members:
            members_item = UUID(members_item_data)

            members.append(members_item)

        _manager_user_id = d.pop("manager_user_id", UNSET)
        manager_user_id: UUID | Unset
        if isinstance(_manager_user_id, Unset):
            manager_user_id = UNSET
        else:
            manager_user_id = UUID(_manager_user_id)

        save_access_group = cls(
            name=name,
            members=members,
            manager_user_id=manager_user_id,
        )

        return save_access_group
