from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.create_company_credit_purchase_kind import CreateCompanyCreditPurchaseKind

T = TypeVar("T", bound="CreateCompanyCreditPurchase")


@_attrs_define
class CreateCompanyCreditPurchase:
    """
    Attributes:
        id (UUID):
        kind (CreateCompanyCreditPurchaseKind):
        credits_ (int):
    """

    id: UUID
    kind: CreateCompanyCreditPurchaseKind
    credits_: int

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        kind = self.kind.value

        credits_ = self.credits_

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "credits": credits_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        kind = CreateCompanyCreditPurchaseKind(d.pop("kind"))

        credits_ = d.pop("credits")

        create_company_credit_purchase = cls(
            id=id,
            kind=kind,
            credits_=credits_,
        )

        return create_company_credit_purchase
