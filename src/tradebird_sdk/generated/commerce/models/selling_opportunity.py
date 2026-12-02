from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.selling_opportunity_object import SellingOpportunityObject
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.selling_opportunity_agent_status import SellingOpportunityAgentStatus
    from ..models.selling_opportunity_buyer import SellingOpportunityBuyer
    from ..models.selling_opportunity_buying_space import SellingOpportunityBuyingSpace


T = TypeVar("T", bound="SellingOpportunity")


@_attrs_define
class SellingOpportunity:
    """
    Attributes:
        object_ (SellingOpportunityObject):
        trade_session_id (UUID):
        buyer (SellingOpportunityBuyer):
        buying_space (SellingOpportunityBuyingSpace):
        last_activity_at (datetime.datetime):
        needs_response (bool):
        brief_summary (None | str | Unset): Legacy field, omitted. Buying briefs are private to the buyer.
        unread_count (int | Unset):
        next_action (None | str | Unset):
        agent_status (SellingOpportunityAgentStatus | Unset):
    """

    object_: SellingOpportunityObject
    trade_session_id: UUID
    buyer: SellingOpportunityBuyer
    buying_space: SellingOpportunityBuyingSpace
    last_activity_at: datetime.datetime
    needs_response: bool
    brief_summary: None | str | Unset = UNSET
    unread_count: int | Unset = UNSET
    next_action: None | str | Unset = UNSET
    agent_status: SellingOpportunityAgentStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        trade_session_id = str(self.trade_session_id)

        buyer = self.buyer.to_dict()

        buying_space = self.buying_space.to_dict()

        last_activity_at = self.last_activity_at.isoformat()

        needs_response = self.needs_response

        brief_summary: None | str | Unset
        if isinstance(self.brief_summary, Unset):
            brief_summary = UNSET
        else:
            brief_summary = self.brief_summary

        unread_count = self.unread_count

        next_action: None | str | Unset
        if isinstance(self.next_action, Unset):
            next_action = UNSET
        else:
            next_action = self.next_action

        agent_status: dict[str, Any] | Unset = UNSET
        if not isinstance(self.agent_status, Unset):
            agent_status = self.agent_status.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "trade_session_id": trade_session_id,
                "buyer": buyer,
                "buying_space": buying_space,
                "last_activity_at": last_activity_at,
                "needs_response": needs_response,
            }
        )
        if brief_summary is not UNSET:
            field_dict["brief_summary"] = brief_summary
        if unread_count is not UNSET:
            field_dict["unread_count"] = unread_count
        if next_action is not UNSET:
            field_dict["next_action"] = next_action
        if agent_status is not UNSET:
            field_dict["agent_status"] = agent_status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.selling_opportunity_agent_status import (
            SellingOpportunityAgentStatus,  # noqa: PLC0415
        )
        from ..models.selling_opportunity_buyer import SellingOpportunityBuyer  # noqa: PLC0415
        from ..models.selling_opportunity_buying_space import (
            SellingOpportunityBuyingSpace,  # noqa: PLC0415
        )

        d = dict(src_dict)
        object_ = SellingOpportunityObject(d.pop("object"))

        trade_session_id = UUID(d.pop("trade_session_id"))

        buyer = SellingOpportunityBuyer.from_dict(d.pop("buyer"))

        buying_space = SellingOpportunityBuyingSpace.from_dict(d.pop("buying_space"))

        last_activity_at = datetime.datetime.fromisoformat(d.pop("last_activity_at"))

        needs_response = d.pop("needs_response")

        def _parse_brief_summary(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brief_summary = _parse_brief_summary(d.pop("brief_summary", UNSET))

        unread_count = d.pop("unread_count", UNSET)

        def _parse_next_action(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_action = _parse_next_action(d.pop("next_action", UNSET))

        _agent_status = d.pop("agent_status", UNSET)
        agent_status: SellingOpportunityAgentStatus | Unset
        if isinstance(_agent_status, Unset):
            agent_status = UNSET
        else:
            agent_status = SellingOpportunityAgentStatus.from_dict(_agent_status)

        selling_opportunity = cls(
            object_=object_,
            trade_session_id=trade_session_id,
            buyer=buyer,
            buying_space=buying_space,
            last_activity_at=last_activity_at,
            needs_response=needs_response,
            brief_summary=brief_summary,
            unread_count=unread_count,
            next_action=next_action,
            agent_status=agent_status,
        )

        selling_opportunity.additional_properties = d
        return selling_opportunity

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
