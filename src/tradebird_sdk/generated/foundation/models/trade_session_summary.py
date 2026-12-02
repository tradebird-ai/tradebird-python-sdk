from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.session_participant_role import SessionParticipantRole
from ..models.trade_session_summary_object import TradeSessionSummaryObject
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.trade_session_summary_buying_space import TradeSessionSummaryBuyingSpace
    from ..models.trade_session_summary_counterparty import TradeSessionSummaryCounterparty
    from ..models.trade_session_summary_latest_message_type_0 import (
        TradeSessionSummaryLatestMessageType0,
    )
    from ..models.trade_session_summary_marketplace_company_type_0 import (
        TradeSessionSummaryMarketplaceCompanyType0,
    )


T = TypeVar("T", bound="TradeSessionSummary")


@_attrs_define
class TradeSessionSummary:
    """
    Attributes:
        object_ (TradeSessionSummaryObject):
        id (UUID):
        my_role (SessionParticipantRole):
        counterparty (TradeSessionSummaryCounterparty):
        buying_space (TradeSessionSummaryBuyingSpace):
        last_activity_at (datetime.datetime):
        unread_count (int):
        needs_response (bool):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        marketplace_company (None | TradeSessionSummaryMarketplaceCompanyType0 | Unset): Public marketplace identity for
            seller conversations that originated from a marketplace company.
        latest_message (None | TradeSessionSummaryLatestMessageType0 | Unset):
    """

    object_: TradeSessionSummaryObject
    id: UUID
    my_role: SessionParticipantRole
    counterparty: TradeSessionSummaryCounterparty
    buying_space: TradeSessionSummaryBuyingSpace
    last_activity_at: datetime.datetime
    unread_count: int
    needs_response: bool
    created_at: datetime.datetime
    updated_at: datetime.datetime
    marketplace_company: None | TradeSessionSummaryMarketplaceCompanyType0 | Unset = UNSET
    latest_message: None | TradeSessionSummaryLatestMessageType0 | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.trade_session_summary_latest_message_type_0 import (
            TradeSessionSummaryLatestMessageType0,  # noqa: PLC0415
        )
        from ..models.trade_session_summary_marketplace_company_type_0 import (
            TradeSessionSummaryMarketplaceCompanyType0,  # noqa: PLC0415
        )

        object_ = self.object_.value

        id = str(self.id)

        my_role = self.my_role.value

        counterparty = self.counterparty.to_dict()

        buying_space = self.buying_space.to_dict()

        last_activity_at = self.last_activity_at.isoformat()

        unread_count = self.unread_count

        needs_response = self.needs_response

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        marketplace_company: dict[str, Any] | None | Unset
        if isinstance(self.marketplace_company, Unset):
            marketplace_company = UNSET
        elif isinstance(self.marketplace_company, TradeSessionSummaryMarketplaceCompanyType0):
            marketplace_company = self.marketplace_company.to_dict()
        else:
            marketplace_company = self.marketplace_company

        latest_message: dict[str, Any] | None | Unset
        if isinstance(self.latest_message, Unset):
            latest_message = UNSET
        elif isinstance(self.latest_message, TradeSessionSummaryLatestMessageType0):
            latest_message = self.latest_message.to_dict()
        else:
            latest_message = self.latest_message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "my_role": my_role,
                "counterparty": counterparty,
                "buying_space": buying_space,
                "last_activity_at": last_activity_at,
                "unread_count": unread_count,
                "needs_response": needs_response,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if marketplace_company is not UNSET:
            field_dict["marketplace_company"] = marketplace_company
        if latest_message is not UNSET:
            field_dict["latest_message"] = latest_message

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.trade_session_summary_buying_space import (
            TradeSessionSummaryBuyingSpace,  # noqa: PLC0415
        )
        from ..models.trade_session_summary_counterparty import (
            TradeSessionSummaryCounterparty,  # noqa: PLC0415
        )
        from ..models.trade_session_summary_latest_message_type_0 import (
            TradeSessionSummaryLatestMessageType0,  # noqa: PLC0415
        )
        from ..models.trade_session_summary_marketplace_company_type_0 import (
            TradeSessionSummaryMarketplaceCompanyType0,  # noqa: PLC0415
        )

        d = dict(src_dict)
        object_ = TradeSessionSummaryObject(d.pop("object"))

        id = UUID(d.pop("id"))

        my_role = SessionParticipantRole(d.pop("my_role"))

        counterparty = TradeSessionSummaryCounterparty.from_dict(d.pop("counterparty"))

        buying_space = TradeSessionSummaryBuyingSpace.from_dict(d.pop("buying_space"))

        last_activity_at = datetime.datetime.fromisoformat(d.pop("last_activity_at"))

        unread_count = d.pop("unread_count")

        needs_response = d.pop("needs_response")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_marketplace_company(
            data: object,
        ) -> None | TradeSessionSummaryMarketplaceCompanyType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                marketplace_company_type_0 = TradeSessionSummaryMarketplaceCompanyType0.from_dict(
                    data
                )

                return marketplace_company_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TradeSessionSummaryMarketplaceCompanyType0 | Unset, data)

        marketplace_company = _parse_marketplace_company(d.pop("marketplace_company", UNSET))

        def _parse_latest_message(
            data: object,
        ) -> None | TradeSessionSummaryLatestMessageType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                latest_message_type_0 = TradeSessionSummaryLatestMessageType0.from_dict(data)

                return latest_message_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TradeSessionSummaryLatestMessageType0 | Unset, data)

        latest_message = _parse_latest_message(d.pop("latest_message", UNSET))

        trade_session_summary = cls(
            object_=object_,
            id=id,
            my_role=my_role,
            counterparty=counterparty,
            buying_space=buying_space,
            last_activity_at=last_activity_at,
            unread_count=unread_count,
            needs_response=needs_response,
            created_at=created_at,
            updated_at=updated_at,
            marketplace_company=marketplace_company,
            latest_message=latest_message,
        )

        trade_session_summary.additional_properties = d
        return trade_session_summary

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
