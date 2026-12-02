from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.access_group import AccessGroup
    from ..models.access_person import AccessPerson


T = TypeVar("T", bound="AccessDirectory")


@_attrs_define
class AccessDirectory:
    """
    Attributes:
        people (list[AccessPerson]):
        groups (list[AccessGroup]):
    """

    people: list[AccessPerson]
    groups: list[AccessGroup]

    def to_dict(self) -> dict[str, Any]:
        people = []
        for people_item_data in self.people:
            people_item = people_item_data.to_dict()
            people.append(people_item)

        groups = []
        for groups_item_data in self.groups:
            groups_item = groups_item_data.to_dict()
            groups.append(groups_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "people": people,
                "groups": groups,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.access_group import AccessGroup  # noqa: PLC0415
        from ..models.access_person import AccessPerson  # noqa: PLC0415

        d = dict(src_dict)
        people = []
        _people = d.pop("people")
        for people_item_data in _people:
            people_item = AccessPerson.from_dict(people_item_data)

            people.append(people_item)

        groups = []
        _groups = d.pop("groups")
        for groups_item_data in _groups:
            groups_item = AccessGroup.from_dict(groups_item_data)

            groups.append(groups_item)

        access_directory = cls(
            people=people,
            groups=groups,
        )

        return access_directory
