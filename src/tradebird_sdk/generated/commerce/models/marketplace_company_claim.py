from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.marketplace_company_claim_status import MarketplaceCompanyClaimStatus

T = TypeVar("T", bound="MarketplaceCompanyClaim")


@_attrs_define
class MarketplaceCompanyClaim:
    """
    Attributes:
        id (UUID):
        company_slug (str):
        requester_email (str):
        email_domain (str):
        matched_domain (str):
        status (MarketplaceCompanyClaimStatus):
        verification_expires_at (datetime.datetime):
        verified_at (datetime.datetime | None):
        created_at (datetime.datetime):
    """

    id: UUID
    company_slug: str
    requester_email: str
    email_domain: str
    matched_domain: str
    status: MarketplaceCompanyClaimStatus
    verification_expires_at: datetime.datetime
    verified_at: datetime.datetime | None
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        company_slug = self.company_slug

        requester_email = self.requester_email

        email_domain = self.email_domain

        matched_domain = self.matched_domain

        status = self.status.value

        verification_expires_at = self.verification_expires_at.isoformat()

        verified_at: None | str
        if isinstance(self.verified_at, datetime.datetime):
            verified_at = self.verified_at.isoformat()
        else:
            verified_at = self.verified_at

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "companySlug": company_slug,
                "requesterEmail": requester_email,
                "emailDomain": email_domain,
                "matchedDomain": matched_domain,
                "status": status,
                "verificationExpiresAt": verification_expires_at,
                "verifiedAt": verified_at,
                "createdAt": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        company_slug = d.pop("companySlug")

        requester_email = d.pop("requesterEmail")

        email_domain = d.pop("emailDomain")

        matched_domain = d.pop("matchedDomain")

        status = MarketplaceCompanyClaimStatus(d.pop("status"))

        verification_expires_at = datetime.datetime.fromisoformat(d.pop("verificationExpiresAt"))

        def _parse_verified_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                verified_at_type_0 = datetime.datetime.fromisoformat(data)

                return verified_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        verified_at = _parse_verified_at(d.pop("verifiedAt"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        marketplace_company_claim = cls(
            id=id,
            company_slug=company_slug,
            requester_email=requester_email,
            email_domain=email_domain,
            matched_domain=matched_domain,
            status=status,
            verification_expires_at=verification_expires_at,
            verified_at=verified_at,
            created_at=created_at,
        )

        marketplace_company_claim.additional_properties = d
        return marketplace_company_claim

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
