from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.workspace_settings_update_tradebird_palette import (
    WorkspaceSettingsUpdateTradebirdPalette,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkspaceSettingsUpdate")


@_attrs_define
class WorkspaceSettingsUpdate:
    """
    Attributes:
        name (str | Unset):
        agent_name (str | Unset):
        tradebird_palette (WorkspaceSettingsUpdateTradebirdPalette | Unset):
    """

    name: str | Unset = UNSET
    agent_name: str | Unset = UNSET
    tradebird_palette: WorkspaceSettingsUpdateTradebirdPalette | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        agent_name = self.agent_name

        tradebird_palette: str | Unset = UNSET
        if not isinstance(self.tradebird_palette, Unset):
            tradebird_palette = self.tradebird_palette.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if agent_name is not UNSET:
            field_dict["agent_name"] = agent_name
        if tradebird_palette is not UNSET:
            field_dict["tradebird_palette"] = tradebird_palette

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        agent_name = d.pop("agent_name", UNSET)

        _tradebird_palette = d.pop("tradebird_palette", UNSET)
        tradebird_palette: WorkspaceSettingsUpdateTradebirdPalette | Unset
        if isinstance(_tradebird_palette, Unset):
            tradebird_palette = UNSET
        else:
            tradebird_palette = WorkspaceSettingsUpdateTradebirdPalette(_tradebird_palette)

        workspace_settings_update = cls(
            name=name,
            agent_name=agent_name,
            tradebird_palette=tradebird_palette,
        )

        return workspace_settings_update
