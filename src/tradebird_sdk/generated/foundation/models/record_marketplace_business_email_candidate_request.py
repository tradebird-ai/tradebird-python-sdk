from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.record_marketplace_business_email_candidate_request_recipient_kind import (
    RecordMarketplaceBusinessEmailCandidateRequestRecipientKind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="RecordMarketplaceBusinessEmailCandidateRequest")


@_attrs_define
class RecordMarketplaceBusinessEmailCandidateRequest:
    """
    Attributes:
        email (str):
        recipient_kind (RecordMarketplaceBusinessEmailCandidateRequestRecipientKind):
        official_source_url (str):
        recipient_name (str | Unset):
        observed_at (datetime.datetime | Unset):
    """

    email: str
    recipient_kind: RecordMarketplaceBusinessEmailCandidateRequestRecipientKind
    official_source_url: str
    recipient_name: str | Unset = UNSET
    observed_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        email = self.email

        recipient_kind = self.recipient_kind.value

        official_source_url = self.official_source_url

        recipient_name = self.recipient_name

        observed_at: str | Unset = UNSET
        if not isinstance(self.observed_at, Unset):
            observed_at = self.observed_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "email": email,
                "recipient_kind": recipient_kind,
                "official_source_url": official_source_url,
            }
        )
        if recipient_name is not UNSET:
            field_dict["recipient_name"] = recipient_name
        if observed_at is not UNSET:
            field_dict["observed_at"] = observed_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        email = d.pop("email")

        recipient_kind = RecordMarketplaceBusinessEmailCandidateRequestRecipientKind(
            d.pop("recipient_kind")
        )

        official_source_url = d.pop("official_source_url")

        recipient_name = d.pop("recipient_name", UNSET)

        _observed_at = d.pop("observed_at", UNSET)
        observed_at: datetime.datetime | Unset
        if isinstance(_observed_at, Unset):
            observed_at = UNSET
        else:
            observed_at = datetime.datetime.fromisoformat(_observed_at)

        record_marketplace_business_email_candidate_request = cls(
            email=email,
            recipient_kind=recipient_kind,
            official_source_url=official_source_url,
            recipient_name=recipient_name,
            observed_at=observed_at,
        )

        record_marketplace_business_email_candidate_request.additional_properties = d
        return record_marketplace_business_email_candidate_request

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
