from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.company_credit_grant_source import CompanyCreditGrantSource

T = TypeVar("T", bound="CompanyCreditGrant")


@_attrs_define
class CompanyCreditGrant:
    """
    Attributes:
        id (UUID):
        source (CompanyCreditGrantSource):
        amount_microcredits (int):
        remaining_microcredits (int):
        reserved_microcredits (int):
        issued_at (datetime.datetime):
        expires_at (datetime.datetime):
        expired (bool):
        frozen (bool):
    """

    id: UUID
    source: CompanyCreditGrantSource
    amount_microcredits: int
    remaining_microcredits: int
    reserved_microcredits: int
    issued_at: datetime.datetime
    expires_at: datetime.datetime
    expired: bool
    frozen: bool

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        source = self.source.value

        amount_microcredits = self.amount_microcredits

        remaining_microcredits = self.remaining_microcredits

        reserved_microcredits = self.reserved_microcredits

        issued_at = self.issued_at.isoformat()

        expires_at = self.expires_at.isoformat()

        expired = self.expired

        frozen = self.frozen

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "source": source,
                "amount_microcredits": amount_microcredits,
                "remaining_microcredits": remaining_microcredits,
                "reserved_microcredits": reserved_microcredits,
                "issued_at": issued_at,
                "expires_at": expires_at,
                "expired": expired,
                "frozen": frozen,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        source = CompanyCreditGrantSource(d.pop("source"))

        amount_microcredits = d.pop("amount_microcredits")

        remaining_microcredits = d.pop("remaining_microcredits")

        reserved_microcredits = d.pop("reserved_microcredits")

        issued_at = datetime.datetime.fromisoformat(d.pop("issued_at"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        expired = d.pop("expired")

        frozen = d.pop("frozen")

        company_credit_grant = cls(
            id=id,
            source=source,
            amount_microcredits=amount_microcredits,
            remaining_microcredits=remaining_microcredits,
            reserved_microcredits=reserved_microcredits,
            issued_at=issued_at,
            expires_at=expires_at,
            expired=expired,
            frozen=frozen,
        )

        return company_credit_grant
