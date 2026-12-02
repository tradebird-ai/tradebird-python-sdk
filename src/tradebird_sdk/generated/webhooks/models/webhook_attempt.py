from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="WebhookAttempt")


@_attrs_define
class WebhookAttempt:
    """
    Attributes:
        id (UUID):
        started_at (datetime.datetime):
        reason (str):
        finished_at (datetime.datetime | Unset):
        http_status (int | Unset):
    """

    id: UUID
    started_at: datetime.datetime
    reason: str
    finished_at: datetime.datetime | Unset = UNSET
    http_status: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        started_at = self.started_at.isoformat()

        reason = self.reason

        finished_at: str | Unset = UNSET
        if not isinstance(self.finished_at, Unset):
            finished_at = self.finished_at.isoformat()

        http_status = self.http_status

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "started_at": started_at,
                "reason": reason,
            }
        )
        if finished_at is not UNSET:
            field_dict["finished_at"] = finished_at
        if http_status is not UNSET:
            field_dict["http_status"] = http_status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        started_at = datetime.datetime.fromisoformat(d.pop("started_at"))

        reason = d.pop("reason")

        _finished_at = d.pop("finished_at", UNSET)
        finished_at: datetime.datetime | Unset
        if isinstance(_finished_at, Unset):
            finished_at = UNSET
        else:
            finished_at = datetime.datetime.fromisoformat(_finished_at)

        http_status = d.pop("http_status", UNSET)

        webhook_attempt = cls(
            id=id,
            started_at=started_at,
            reason=reason,
            finished_at=finished_at,
            http_status=http_status,
        )

        return webhook_attempt
