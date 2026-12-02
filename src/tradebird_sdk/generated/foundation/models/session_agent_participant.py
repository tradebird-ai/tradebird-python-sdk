from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.session_participant_role import SessionParticipantRole
from ..models.trade_bird_palette import TradeBirdPalette

T = TypeVar("T", bound="SessionAgentParticipant")


@_attrs_define
class SessionAgentParticipant:
    """
    Attributes:
        role (SessionParticipantRole):
        display_name (str):
        tradebird_palette (TradeBirdPalette): Named TradeBird avatar palette used across the organization.
    """

    role: SessionParticipantRole
    display_name: str
    tradebird_palette: TradeBirdPalette
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        role = self.role.value

        display_name = self.display_name

        tradebird_palette = self.tradebird_palette.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "role": role,
                "display_name": display_name,
                "tradebird_palette": tradebird_palette,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        role = SessionParticipantRole(d.pop("role"))

        display_name = d.pop("display_name")

        tradebird_palette = TradeBirdPalette(d.pop("tradebird_palette"))

        session_agent_participant = cls(
            role=role,
            display_name=display_name,
            tradebird_palette=tradebird_palette,
        )

        session_agent_participant.additional_properties = d
        return session_agent_participant

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
