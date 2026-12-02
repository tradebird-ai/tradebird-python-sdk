from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.access_resource_reference import AccessResourceReference


T = TypeVar("T", bound="AccessGroup")


@_attrs_define
class AccessGroup:
    """
    Attributes:
        id (UUID):
        name (str):
        manager_user_id (UUID):
        members (list[UUID]):
        can_manage (bool):
        can_reassign_manager (bool | Unset):
        resources (list[AccessResourceReference] | Unset): Only references the current person can access; hidden
            dependencies are never named.
    """

    id: UUID
    name: str
    manager_user_id: UUID
    members: list[UUID]
    can_manage: bool
    can_reassign_manager: bool | Unset = UNSET
    resources: list[AccessResourceReference] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        manager_user_id = str(self.manager_user_id)

        members = []
        for members_item_data in self.members:
            members_item = str(members_item_data)
            members.append(members_item)

        can_manage = self.can_manage

        can_reassign_manager = self.can_reassign_manager

        resources: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.resources, Unset):
            resources = []
            for resources_item_data in self.resources:
                resources_item = resources_item_data.to_dict()
                resources.append(resources_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "manager_user_id": manager_user_id,
                "members": members,
                "can_manage": can_manage,
            }
        )
        if can_reassign_manager is not UNSET:
            field_dict["can_reassign_manager"] = can_reassign_manager
        if resources is not UNSET:
            field_dict["resources"] = resources

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.access_resource_reference import AccessResourceReference  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        manager_user_id = UUID(d.pop("manager_user_id"))

        members = []
        _members = d.pop("members")
        for members_item_data in _members:
            members_item = UUID(members_item_data)

            members.append(members_item)

        can_manage = d.pop("can_manage")

        can_reassign_manager = d.pop("can_reassign_manager", UNSET)

        _resources = d.pop("resources", UNSET)
        resources: list[AccessResourceReference] | Unset = UNSET
        if _resources is not UNSET:
            resources = []
            for resources_item_data in _resources:
                resources_item = AccessResourceReference.from_dict(resources_item_data)

                resources.append(resources_item)

        access_group = cls(
            id=id,
            name=name,
            manager_user_id=manager_user_id,
            members=members,
            can_manage=can_manage,
            can_reassign_manager=can_reassign_manager,
            resources=resources,
        )

        return access_group
