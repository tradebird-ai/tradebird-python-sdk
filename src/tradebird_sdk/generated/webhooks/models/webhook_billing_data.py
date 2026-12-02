from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.webhook_billing_data_change import WebhookBillingDataChange
from ..types import UNSET, Unset

T = TypeVar("T", bound="WebhookBillingData")


@_attrs_define
class WebhookBillingData:
    """
    Attributes:
        company_id (UUID):
        change (WebhookBillingDataChange):
        reference (str):
        credits_microcredits (int | Unset):
        recoverable_until (datetime.datetime | Unset):
    """

    company_id: UUID
    change: WebhookBillingDataChange
    reference: str
    credits_microcredits: int | Unset = UNSET
    recoverable_until: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        company_id = str(self.company_id)

        change = self.change.value

        reference = self.reference

        credits_microcredits = self.credits_microcredits

        recoverable_until: str | Unset = UNSET
        if not isinstance(self.recoverable_until, Unset):
            recoverable_until = self.recoverable_until.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "company_id": company_id,
                "change": change,
                "reference": reference,
            }
        )
        if credits_microcredits is not UNSET:
            field_dict["credits_microcredits"] = credits_microcredits
        if recoverable_until is not UNSET:
            field_dict["recoverable_until"] = recoverable_until

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        company_id = UUID(d.pop("company_id"))

        change = WebhookBillingDataChange(d.pop("change"))

        reference = d.pop("reference")

        credits_microcredits = d.pop("credits_microcredits", UNSET)

        _recoverable_until = d.pop("recoverable_until", UNSET)
        recoverable_until: datetime.datetime | Unset
        if isinstance(_recoverable_until, Unset):
            recoverable_until = UNSET
        else:
            recoverable_until = datetime.datetime.fromisoformat(_recoverable_until)

        webhook_billing_data = cls(
            company_id=company_id,
            change=change,
            reference=reference,
            credits_microcredits=credits_microcredits,
            recoverable_until=recoverable_until,
        )

        return webhook_billing_data
