from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.buying_space_object import BuyingSpaceObject
from ..models.buying_space_status import BuyingSpaceStatus
from ..models.buying_space_title_source import BuyingSpaceTitleSource
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.buying_space_brief import BuyingSpaceBrief
    from ..models.buying_space_decision_context import BuyingSpaceDecisionContext
    from ..models.trade_session import TradeSession


T = TypeVar("T", bound="BuyingSpaceWithSessions")


@_attrs_define
class BuyingSpaceWithSessions:
    """
    Attributes:
        object_ (BuyingSpaceObject):
        id (UUID):
        tenant_id (UUID):
        title (str):
        title_source (BuyingSpaceTitleSource):
        brief (BuyingSpaceBrief):
        status (BuyingSpaceStatus):
        created_by (UUID):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        sessions (list[TradeSession]):
        decision (BuyingSpaceDecisionContext):
        session_count (int | Unset):
    """

    object_: BuyingSpaceObject
    id: UUID
    tenant_id: UUID
    title: str
    title_source: BuyingSpaceTitleSource
    brief: BuyingSpaceBrief
    status: BuyingSpaceStatus
    created_by: UUID
    created_at: datetime.datetime
    updated_at: datetime.datetime
    sessions: list[TradeSession]
    decision: BuyingSpaceDecisionContext
    session_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        tenant_id = str(self.tenant_id)

        title = self.title

        title_source = self.title_source.value

        brief = self.brief.to_dict()

        status = self.status.value

        created_by = str(self.created_by)

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        sessions = []
        for sessions_item_data in self.sessions:
            sessions_item = sessions_item_data.to_dict()
            sessions.append(sessions_item)

        decision = self.decision.to_dict()

        session_count = self.session_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "tenant_id": tenant_id,
                "title": title,
                "title_source": title_source,
                "brief": brief,
                "status": status,
                "created_by": created_by,
                "created_at": created_at,
                "updated_at": updated_at,
                "sessions": sessions,
                "decision": decision,
            }
        )
        if session_count is not UNSET:
            field_dict["session_count"] = session_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.buying_space_brief import BuyingSpaceBrief  # noqa: PLC0415
        from ..models.buying_space_decision_context import (
            BuyingSpaceDecisionContext,  # noqa: PLC0415
        )
        from ..models.trade_session import TradeSession  # noqa: PLC0415

        d = dict(src_dict)
        object_ = BuyingSpaceObject(d.pop("object"))

        id = UUID(d.pop("id"))

        tenant_id = UUID(d.pop("tenant_id"))

        title = d.pop("title")

        title_source = BuyingSpaceTitleSource(d.pop("title_source"))

        brief = BuyingSpaceBrief.from_dict(d.pop("brief"))

        status = BuyingSpaceStatus(d.pop("status"))

        created_by = UUID(d.pop("created_by"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        sessions = []
        _sessions = d.pop("sessions")
        for sessions_item_data in _sessions:
            sessions_item = TradeSession.from_dict(sessions_item_data)

            sessions.append(sessions_item)

        decision = BuyingSpaceDecisionContext.from_dict(d.pop("decision"))

        session_count = d.pop("session_count", UNSET)

        buying_space_with_sessions = cls(
            object_=object_,
            id=id,
            tenant_id=tenant_id,
            title=title,
            title_source=title_source,
            brief=brief,
            status=status,
            created_by=created_by,
            created_at=created_at,
            updated_at=updated_at,
            sessions=sessions,
            decision=decision,
            session_count=session_count,
        )

        buying_space_with_sessions.additional_properties = d
        return buying_space_with_sessions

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
