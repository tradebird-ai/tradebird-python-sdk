from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="KeyActivity")


@_attrs_define
class KeyActivity:
    """
    Attributes:
        id (UUID):
        operation (str):
        request_id (str):
        status (int):
        occurred_at (datetime.datetime):
    """

    id: UUID
    operation: str
    request_id: str
    status: int
    occurred_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        operation = self.operation

        request_id = self.request_id

        status = self.status

        occurred_at = self.occurred_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "operation": operation,
                "request_id": request_id,
                "status": status,
                "occurred_at": occurred_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        operation = d.pop("operation")

        request_id = d.pop("request_id")

        status = d.pop("status")

        occurred_at = datetime.datetime.fromisoformat(d.pop("occurred_at"))

        key_activity = cls(
            id=id,
            operation=operation,
            request_id=request_id,
            status=status,
            occurred_at=occurred_at,
        )

        return key_activity
