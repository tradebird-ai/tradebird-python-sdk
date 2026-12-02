from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="ImportAuthoringAgent")


@_attrs_define
class ImportAuthoringAgent:
    """
    Attributes:
        agent_id (UUID):
        directory (str):
        disclose_source (bool):
        editor_session_id (UUID):
        editor_generation (int):
    """

    agent_id: UUID
    directory: str
    disclose_source: bool
    editor_session_id: UUID
    editor_generation: int

    def to_dict(self) -> dict[str, Any]:
        agent_id = str(self.agent_id)

        directory = self.directory

        disclose_source = self.disclose_source

        editor_session_id = str(self.editor_session_id)

        editor_generation = self.editor_generation

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agent_id": agent_id,
                "directory": directory,
                "disclose_source": disclose_source,
                "editor_session_id": editor_session_id,
                "editor_generation": editor_generation,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        agent_id = UUID(d.pop("agent_id"))

        directory = d.pop("directory")

        disclose_source = d.pop("disclose_source")

        editor_session_id = UUID(d.pop("editor_session_id"))

        editor_generation = d.pop("editor_generation")

        import_authoring_agent = cls(
            agent_id=agent_id,
            directory=directory,
            disclose_source=disclose_source,
            editor_session_id=editor_session_id,
            editor_generation=editor_generation,
        )

        return import_authoring_agent
