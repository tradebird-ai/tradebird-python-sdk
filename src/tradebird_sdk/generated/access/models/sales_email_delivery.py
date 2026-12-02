from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.sales_email_delivery_state import SalesEmailDeliveryState
from ..types import UNSET, Unset

T = TypeVar("T", bound="SalesEmailDelivery")


@_attrs_define
class SalesEmailDelivery:
    """
    Attributes:
        id (UUID):
        state (SalesEmailDeliveryState):
        updated_at (datetime.datetime):
        is_test (bool):
        error_code (str | Unset): Bounded platform error code; no provider response or private content.
    """

    id: UUID
    state: SalesEmailDeliveryState
    updated_at: datetime.datetime
    is_test: bool
    error_code: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        state = self.state.value

        updated_at = self.updated_at.isoformat()

        is_test = self.is_test

        error_code = self.error_code

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "state": state,
                "updated_at": updated_at,
                "is_test": is_test,
            }
        )
        if error_code is not UNSET:
            field_dict["error_code"] = error_code

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        state = SalesEmailDeliveryState(d.pop("state"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        is_test = d.pop("is_test")

        error_code = d.pop("error_code", UNSET)

        sales_email_delivery = cls(
            id=id,
            state=state,
            updated_at=updated_at,
            is_test=is_test,
            error_code=error_code,
        )

        return sales_email_delivery
