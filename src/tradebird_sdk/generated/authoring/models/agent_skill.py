from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="AgentSkill")


@_attrs_define
class AgentSkill:
    """A standard SKILL.md procedure packaged with the agent's private code. It supplies guidance, never permissions or
    credentials.

        Attributes:
            name (str):
            description (str):
            path (str): Path to SKILL.md relative to agent.json, inside packaged source. The native loader verifies its name
                and description against this declaration.
    """

    name: str
    description: str
    path: str

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description = self.description

        path = self.path

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "description": description,
                "path": path,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        description = d.pop("description")

        path = d.pop("path")

        agent_skill = cls(
            name=name,
            description=description,
            path=path,
        )

        return agent_skill
