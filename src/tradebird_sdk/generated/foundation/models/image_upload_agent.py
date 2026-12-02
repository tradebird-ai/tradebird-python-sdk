from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="ImageUploadAgent")


@_attrs_define
class ImageUploadAgent:
    """
    Attributes:
        agent_id (UUID):
        entrypoint (str):
    """

    agent_id: UUID
    entrypoint: str

    def to_dict(self) -> dict[str, Any]:
        agent_id = str(self.agent_id)

        entrypoint = self.entrypoint

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agent_id": agent_id,
                "entrypoint": entrypoint,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        agent_id = UUID(d.pop("agent_id"))

        entrypoint = d.pop("entrypoint")

        image_upload_agent = cls(
            agent_id=agent_id,
            entrypoint=entrypoint,
        )

        return image_upload_agent
