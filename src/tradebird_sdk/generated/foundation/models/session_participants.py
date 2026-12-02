from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.session_agent_participant import SessionAgentParticipant
    from ..models.session_human_participant import SessionHumanParticipant


T = TypeVar("T", bound="SessionParticipants")


@_attrs_define
class SessionParticipants:
    """
    Attributes:
        buyer_humans (list[SessionHumanParticipant]):
        seller_humans (list[SessionHumanParticipant]):
        buyer_agent (SessionAgentParticipant):
        seller_agent (SessionAgentParticipant):
    """

    buyer_humans: list[SessionHumanParticipant]
    seller_humans: list[SessionHumanParticipant]
    buyer_agent: SessionAgentParticipant
    seller_agent: SessionAgentParticipant
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        buyer_humans = []
        for buyer_humans_item_data in self.buyer_humans:
            buyer_humans_item = buyer_humans_item_data.to_dict()
            buyer_humans.append(buyer_humans_item)

        seller_humans = []
        for seller_humans_item_data in self.seller_humans:
            seller_humans_item = seller_humans_item_data.to_dict()
            seller_humans.append(seller_humans_item)

        buyer_agent = self.buyer_agent.to_dict()

        seller_agent = self.seller_agent.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "buyer_humans": buyer_humans,
                "seller_humans": seller_humans,
                "buyer_agent": buyer_agent,
                "seller_agent": seller_agent,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.session_agent_participant import SessionAgentParticipant  # noqa: PLC0415
        from ..models.session_human_participant import SessionHumanParticipant  # noqa: PLC0415

        d = dict(src_dict)
        buyer_humans = []
        _buyer_humans = d.pop("buyer_humans")
        for buyer_humans_item_data in _buyer_humans:
            buyer_humans_item = SessionHumanParticipant.from_dict(buyer_humans_item_data)

            buyer_humans.append(buyer_humans_item)

        seller_humans = []
        _seller_humans = d.pop("seller_humans")
        for seller_humans_item_data in _seller_humans:
            seller_humans_item = SessionHumanParticipant.from_dict(seller_humans_item_data)

            seller_humans.append(seller_humans_item)

        buyer_agent = SessionAgentParticipant.from_dict(d.pop("buyer_agent"))

        seller_agent = SessionAgentParticipant.from_dict(d.pop("seller_agent"))

        session_participants = cls(
            buyer_humans=buyer_humans,
            seller_humans=seller_humans,
            buyer_agent=buyer_agent,
            seller_agent=seller_agent,
        )

        session_participants.additional_properties = d
        return session_participants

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
