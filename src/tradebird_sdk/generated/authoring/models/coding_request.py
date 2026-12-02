from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.coding_request_reason import CodingRequestReason
from ..models.coding_request_state import CodingRequestState

T = TypeVar("T", bound="CodingRequest")


@_attrs_define
class CodingRequest:
    """
    Attributes:
        id (UUID):
        session_id (UUID):
        state (CodingRequestState):
        reason (CodingRequestReason):
        summary (str):
        active_milliseconds (int):
        created_at (datetime.datetime):
    """

    id: UUID
    session_id: UUID
    state: CodingRequestState
    reason: CodingRequestReason
    summary: str
    active_milliseconds: int
    created_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        session_id = str(self.session_id)

        state = self.state.value

        reason = self.reason.value

        summary = self.summary

        active_milliseconds = self.active_milliseconds

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "session_id": session_id,
                "state": state,
                "reason": reason,
                "summary": summary,
                "active_milliseconds": active_milliseconds,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        session_id = UUID(d.pop("session_id"))

        state = CodingRequestState(d.pop("state"))

        reason = CodingRequestReason(d.pop("reason"))

        summary = d.pop("summary")

        active_milliseconds = d.pop("active_milliseconds")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        coding_request = cls(
            id=id,
            session_id=session_id,
            state=state,
            reason=reason,
            summary=summary,
            active_milliseconds=active_milliseconds,
            created_at=created_at,
        )

        return coding_request
