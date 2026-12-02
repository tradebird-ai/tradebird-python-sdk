from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.company_credit_purchase_kind import CompanyCreditPurchaseKind
from ..models.company_credit_purchase_state import CompanyCreditPurchaseState

T = TypeVar("T", bound="CompanyCreditPurchase")


@_attrs_define
class CompanyCreditPurchase:
    """
    Attributes:
        id (UUID):
        kind (CompanyCreditPurchaseKind):
        credits_ (int):
        net_eur_cents (int):
        state (CompanyCreditPurchaseState):
        checkout_url (str):
        created_at (datetime.datetime):
    """

    id: UUID
    kind: CompanyCreditPurchaseKind
    credits_: int
    net_eur_cents: int
    state: CompanyCreditPurchaseState
    checkout_url: str
    created_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        kind = self.kind.value

        credits_ = self.credits_

        net_eur_cents = self.net_eur_cents

        state = self.state.value

        checkout_url = self.checkout_url

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "credits": credits_,
                "net_eur_cents": net_eur_cents,
                "state": state,
                "checkout_url": checkout_url,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        kind = CompanyCreditPurchaseKind(d.pop("kind"))

        credits_ = d.pop("credits")

        net_eur_cents = d.pop("net_eur_cents")

        state = CompanyCreditPurchaseState(d.pop("state"))

        checkout_url = d.pop("checkout_url")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        company_credit_purchase = cls(
            id=id,
            kind=kind,
            credits_=credits_,
            net_eur_cents=net_eur_cents,
            state=state,
            checkout_url=checkout_url,
            created_at=created_at,
        )

        return company_credit_purchase
