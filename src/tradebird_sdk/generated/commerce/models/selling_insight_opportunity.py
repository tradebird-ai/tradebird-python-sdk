from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SellingInsightOpportunity")


@_attrs_define
class SellingInsightOpportunity:
    """
    Attributes:
        trade_session_id (UUID):
        buyer_name (str):
        buying_space_title (str): Legacy field, always empty. Buying-space titles are private to the buyer.
        last_activity_at (datetime.datetime):
        needs_response (bool):
        buying_space_id (None | Unset | UUID):
        brief_summary (None | str | Unset): Legacy field, omitted. Buying briefs are private to the buyer.
        next_action (None | str | Unset):
    """

    trade_session_id: UUID
    buyer_name: str
    buying_space_title: str
    last_activity_at: datetime.datetime
    needs_response: bool
    buying_space_id: None | Unset | UUID = UNSET
    brief_summary: None | str | Unset = UNSET
    next_action: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        trade_session_id = str(self.trade_session_id)

        buyer_name = self.buyer_name

        buying_space_title = self.buying_space_title

        last_activity_at = self.last_activity_at.isoformat()

        needs_response = self.needs_response

        buying_space_id: None | str | Unset
        if isinstance(self.buying_space_id, Unset):
            buying_space_id = UNSET
        elif isinstance(self.buying_space_id, UUID):
            buying_space_id = str(self.buying_space_id)
        else:
            buying_space_id = self.buying_space_id

        brief_summary: None | str | Unset
        if isinstance(self.brief_summary, Unset):
            brief_summary = UNSET
        else:
            brief_summary = self.brief_summary

        next_action: None | str | Unset
        if isinstance(self.next_action, Unset):
            next_action = UNSET
        else:
            next_action = self.next_action

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "trade_session_id": trade_session_id,
                "buyer_name": buyer_name,
                "buying_space_title": buying_space_title,
                "last_activity_at": last_activity_at,
                "needs_response": needs_response,
            }
        )
        if buying_space_id is not UNSET:
            field_dict["buying_space_id"] = buying_space_id
        if brief_summary is not UNSET:
            field_dict["brief_summary"] = brief_summary
        if next_action is not UNSET:
            field_dict["next_action"] = next_action

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        trade_session_id = UUID(d.pop("trade_session_id"))

        buyer_name = d.pop("buyer_name")

        buying_space_title = d.pop("buying_space_title")

        last_activity_at = datetime.datetime.fromisoformat(d.pop("last_activity_at"))

        needs_response = d.pop("needs_response")

        def _parse_buying_space_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                buying_space_id_type_0 = UUID(data)

                return buying_space_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        buying_space_id = _parse_buying_space_id(d.pop("buying_space_id", UNSET))

        def _parse_brief_summary(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        brief_summary = _parse_brief_summary(d.pop("brief_summary", UNSET))

        def _parse_next_action(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        next_action = _parse_next_action(d.pop("next_action", UNSET))

        selling_insight_opportunity = cls(
            trade_session_id=trade_session_id,
            buyer_name=buyer_name,
            buying_space_title=buying_space_title,
            last_activity_at=last_activity_at,
            needs_response=needs_response,
            buying_space_id=buying_space_id,
            brief_summary=brief_summary,
            next_action=next_action,
        )

        selling_insight_opportunity.additional_properties = d
        return selling_insight_opportunity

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
