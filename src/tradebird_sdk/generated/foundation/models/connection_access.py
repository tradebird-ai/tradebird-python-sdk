from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="ConnectionAccess")


@_attrs_define
class ConnectionAccess:
    """
    Attributes:
        company (bool):
        users (list[UUID]):
        groups (list[UUID]):
        capabilities (list[str]):
    """

    company: bool
    users: list[UUID]
    groups: list[UUID]
    capabilities: list[str]

    def to_dict(self) -> dict[str, Any]:
        company = self.company

        users = []
        for users_item_data in self.users:
            users_item = str(users_item_data)
            users.append(users_item)

        groups = []
        for groups_item_data in self.groups:
            groups_item = str(groups_item_data)
            groups.append(groups_item)

        capabilities = self.capabilities

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "company": company,
                "users": users,
                "groups": groups,
                "capabilities": capabilities,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        company = d.pop("company")

        users = []
        _users = d.pop("users")
        for users_item_data in _users:
            users_item = UUID(users_item_data)

            users.append(users_item)

        groups = []
        _groups = d.pop("groups")
        for groups_item_data in _groups:
            groups_item = UUID(groups_item_data)

            groups.append(groups_item)

        capabilities = cast(list[str], d.pop("capabilities"))

        connection_access = cls(
            company=company,
            users=users,
            groups=groups,
            capabilities=capabilities,
        )

        return connection_access
