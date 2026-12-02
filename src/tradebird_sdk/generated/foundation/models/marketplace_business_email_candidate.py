from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.marketplace_business_email_candidate_object import (
    MarketplaceBusinessEmailCandidateObject,
)
from ..models.marketplace_business_email_candidate_recipient_kind import (
    MarketplaceBusinessEmailCandidateRecipientKind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketplaceBusinessEmailCandidate")


@_attrs_define
class MarketplaceBusinessEmailCandidate:
    """
    Attributes:
        object_ (MarketplaceBusinessEmailCandidateObject):
        id (UUID):
        marketplace_company_id (UUID):
        email (str):
        recipient_kind (MarketplaceBusinessEmailCandidateRecipientKind):
        official_source_url (str):
        official_website_domain (str):
        observed_at (datetime.datetime):
        recipient_name (str | Unset):
    """

    object_: MarketplaceBusinessEmailCandidateObject
    id: UUID
    marketplace_company_id: UUID
    email: str
    recipient_kind: MarketplaceBusinessEmailCandidateRecipientKind
    official_source_url: str
    official_website_domain: str
    observed_at: datetime.datetime
    recipient_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        marketplace_company_id = str(self.marketplace_company_id)

        email = self.email

        recipient_kind = self.recipient_kind.value

        official_source_url = self.official_source_url

        official_website_domain = self.official_website_domain

        observed_at = self.observed_at.isoformat()

        recipient_name = self.recipient_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "marketplace_company_id": marketplace_company_id,
                "email": email,
                "recipient_kind": recipient_kind,
                "official_source_url": official_source_url,
                "official_website_domain": official_website_domain,
                "observed_at": observed_at,
            }
        )
        if recipient_name is not UNSET:
            field_dict["recipient_name"] = recipient_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = MarketplaceBusinessEmailCandidateObject(d.pop("object"))

        id = UUID(d.pop("id"))

        marketplace_company_id = UUID(d.pop("marketplace_company_id"))

        email = d.pop("email")

        recipient_kind = MarketplaceBusinessEmailCandidateRecipientKind(d.pop("recipient_kind"))

        official_source_url = d.pop("official_source_url")

        official_website_domain = d.pop("official_website_domain")

        observed_at = datetime.datetime.fromisoformat(d.pop("observed_at"))

        recipient_name = d.pop("recipient_name", UNSET)

        marketplace_business_email_candidate = cls(
            object_=object_,
            id=id,
            marketplace_company_id=marketplace_company_id,
            email=email,
            recipient_kind=recipient_kind,
            official_source_url=official_source_url,
            official_website_domain=official_website_domain,
            observed_at=observed_at,
            recipient_name=recipient_name,
        )

        marketplace_business_email_candidate.additional_properties = d
        return marketplace_business_email_candidate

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
