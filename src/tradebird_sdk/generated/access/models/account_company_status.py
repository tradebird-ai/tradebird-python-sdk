from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.account_company_status_status import AccountCompanyStatusStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="AccountCompanyStatus")


@_attrs_define
class AccountCompanyStatus:
    """
    Attributes:
        id (UUID):
        status (AccountCompanyStatusStatus):
        closed_at (datetime.datetime | Unset): Present only after workspace closure committed.
    """

    id: UUID
    status: AccountCompanyStatusStatus
    closed_at: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        status = self.status.value

        closed_at: str | Unset = UNSET
        if not isinstance(self.closed_at, Unset):
            closed_at = self.closed_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "status": status,
            }
        )
        if closed_at is not UNSET:
            field_dict["closed_at"] = closed_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        status = AccountCompanyStatusStatus(d.pop("status"))

        _closed_at = d.pop("closed_at", UNSET)
        closed_at: datetime.datetime | Unset
        if isinstance(_closed_at, Unset):
            closed_at = UNSET
        else:
            closed_at = datetime.datetime.fromisoformat(_closed_at)

        account_company_status = cls(
            id=id,
            status=status,
            closed_at=closed_at,
        )

        return account_company_status
