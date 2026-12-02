from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="WorkspaceSettings")


@_attrs_define
class WorkspaceSettings:
    """
    Attributes:
        id (UUID):
        name (str):
        agent_name (str):
        tradebird_palette (str):
        updated_at (datetime.datetime):
    """

    id: UUID
    name: str
    agent_name: str
    tradebird_palette: str
    updated_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        agent_name = self.agent_name

        tradebird_palette = self.tradebird_palette

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "agent_name": agent_name,
                "tradebird_palette": tradebird_palette,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        agent_name = d.pop("agent_name")

        tradebird_palette = d.pop("tradebird_palette")

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        workspace_settings = cls(
            id=id,
            name=name,
            agent_name=agent_name,
            tradebird_palette=tradebird_palette,
            updated_at=updated_at,
        )

        return workspace_settings
