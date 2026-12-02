from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="AgentIdentity")


@_attrs_define
class AgentIdentity:
    """
    Attributes:
        id (UUID):
        name (str):
        published (bool | Unset): Whether this agent has an active published revision.
        can_manage (bool | Unset):
        built_in (bool | Unset): Created as Tradebird's built-in company assistant. Stable across renames and main-agent
            selection changes; does not grant access or imply public discovery.
    """

    id: UUID
    name: str
    published: bool | Unset = UNSET
    can_manage: bool | Unset = UNSET
    built_in: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        published = self.published

        can_manage = self.can_manage

        built_in = self.built_in

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
            }
        )
        if published is not UNSET:
            field_dict["published"] = published
        if can_manage is not UNSET:
            field_dict["can_manage"] = can_manage
        if built_in is not UNSET:
            field_dict["built_in"] = built_in

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        published = d.pop("published", UNSET)

        can_manage = d.pop("can_manage", UNSET)

        built_in = d.pop("built_in", UNSET)

        agent_identity = cls(
            id=id,
            name=name,
            published=published,
            can_manage=can_manage,
            built_in=built_in,
        )

        return agent_identity
