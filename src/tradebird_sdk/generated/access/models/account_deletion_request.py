from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.account_deletion_request_status import AccountDeletionRequestStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="AccountDeletionRequest")


@_attrs_define
class AccountDeletionRequest:
    """
    Attributes:
        id (UUID):
        status (AccountDeletionRequestStatus):
        expires_at (datetime.datetime):
        handoff_url (str):
        status_mcp_url (str):
        completed_at (datetime.datetime | Unset):
    """

    id: UUID
    status: AccountDeletionRequestStatus
    expires_at: datetime.datetime
    handoff_url: str
    status_mcp_url: str
    completed_at: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        status = self.status.value

        expires_at = self.expires_at.isoformat()

        handoff_url = self.handoff_url

        status_mcp_url = self.status_mcp_url

        completed_at: str | Unset = UNSET
        if not isinstance(self.completed_at, Unset):
            completed_at = self.completed_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "status": status,
                "expires_at": expires_at,
                "handoff_url": handoff_url,
                "status_mcp_url": status_mcp_url,
            }
        )
        if completed_at is not UNSET:
            field_dict["completed_at"] = completed_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        status = AccountDeletionRequestStatus(d.pop("status"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        handoff_url = d.pop("handoff_url")

        status_mcp_url = d.pop("status_mcp_url")

        _completed_at = d.pop("completed_at", UNSET)
        completed_at: datetime.datetime | Unset
        if isinstance(_completed_at, Unset):
            completed_at = UNSET
        else:
            completed_at = datetime.datetime.fromisoformat(_completed_at)

        account_deletion_request = cls(
            id=id,
            status=status,
            expires_at=expires_at,
            handoff_url=handoff_url,
            status_mcp_url=status_mcp_url,
            completed_at=completed_at,
        )

        return account_deletion_request
