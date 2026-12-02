from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.webhook_delivery_status import WebhookDeliveryStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="WebhookDelivery")


@_attrs_define
class WebhookDelivery:
    """
    Attributes:
        id (UUID):
        event_id (UUID):
        status (WebhookDeliveryStatus):
        attempts (int):
        next_attempt_at (datetime.datetime):
        deadline (datetime.datetime):
        reason (str):
        synthetic (bool):
        created_at (datetime.datetime):
        http_status (int | Unset):
    """

    id: UUID
    event_id: UUID
    status: WebhookDeliveryStatus
    attempts: int
    next_attempt_at: datetime.datetime
    deadline: datetime.datetime
    reason: str
    synthetic: bool
    created_at: datetime.datetime
    http_status: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        event_id = str(self.event_id)

        status = self.status.value

        attempts = self.attempts

        next_attempt_at = self.next_attempt_at.isoformat()

        deadline = self.deadline.isoformat()

        reason = self.reason

        synthetic = self.synthetic

        created_at = self.created_at.isoformat()

        http_status = self.http_status

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "event_id": event_id,
                "status": status,
                "attempts": attempts,
                "next_attempt_at": next_attempt_at,
                "deadline": deadline,
                "reason": reason,
                "synthetic": synthetic,
                "created_at": created_at,
            }
        )
        if http_status is not UNSET:
            field_dict["http_status"] = http_status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        event_id = UUID(d.pop("event_id"))

        status = WebhookDeliveryStatus(d.pop("status"))

        attempts = d.pop("attempts")

        next_attempt_at = datetime.datetime.fromisoformat(d.pop("next_attempt_at"))

        deadline = datetime.datetime.fromisoformat(d.pop("deadline"))

        reason = d.pop("reason")

        synthetic = d.pop("synthetic")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        http_status = d.pop("http_status", UNSET)

        webhook_delivery = cls(
            id=id,
            event_id=event_id,
            status=status,
            attempts=attempts,
            next_attempt_at=next_attempt_at,
            deadline=deadline,
            reason=reason,
            synthetic=synthetic,
            created_at=created_at,
            http_status=http_status,
        )

        return webhook_delivery
