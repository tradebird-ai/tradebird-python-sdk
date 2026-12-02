from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.company_credit_receipt_category import CompanyCreditReceiptCategory
from ..models.company_credit_receipt_state import CompanyCreditReceiptState

T = TypeVar("T", bound="CompanyCreditReceipt")


@_attrs_define
class CompanyCreditReceipt:
    """
    Attributes:
        id (UUID):
        category (CompanyCreditReceiptCategory):
        state (CompanyCreditReceiptState):
        used_microcredits (int):
        reserved_microcredits (int):
        created_at (datetime.datetime):
    """

    id: UUID
    category: CompanyCreditReceiptCategory
    state: CompanyCreditReceiptState
    used_microcredits: int
    reserved_microcredits: int
    created_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        category = self.category.value

        state = self.state.value

        used_microcredits = self.used_microcredits

        reserved_microcredits = self.reserved_microcredits

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "category": category,
                "state": state,
                "used_microcredits": used_microcredits,
                "reserved_microcredits": reserved_microcredits,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        category = CompanyCreditReceiptCategory(d.pop("category"))

        state = CompanyCreditReceiptState(d.pop("state"))

        used_microcredits = d.pop("used_microcredits")

        reserved_microcredits = d.pop("reserved_microcredits")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        company_credit_receipt = cls(
            id=id,
            category=category,
            state=state,
            used_microcredits=used_microcredits,
            reserved_microcredits=reserved_microcredits,
            created_at=created_at,
        )

        return company_credit_receipt
