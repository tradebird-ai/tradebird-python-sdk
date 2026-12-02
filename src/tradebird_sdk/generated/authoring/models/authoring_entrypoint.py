from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="AuthoringEntrypoint")


@_attrs_define
class AuthoringEntrypoint:
    """
    Attributes:
        key (str):
        agent_id (UUID):
    """

    key: str
    agent_id: UUID

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        agent_id = str(self.agent_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "agent_id": agent_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        agent_id = UUID(d.pop("agent_id"))

        authoring_entrypoint = cls(
            key=key,
            agent_id=agent_id,
        )

        return authoring_entrypoint
