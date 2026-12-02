from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SellerProfilePendingClaim")


@_attrs_define
class SellerProfilePendingClaim:
    """
    Attributes:
        id (UUID):
        company_display_name (str):
        company_slug (str):
        requester_email (str):
        verification_expires_at (datetime.datetime):
        email_delivery_failed (bool):
    """

    id: UUID
    company_display_name: str
    company_slug: str
    requester_email: str
    verification_expires_at: datetime.datetime
    email_delivery_failed: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        company_display_name = self.company_display_name

        company_slug = self.company_slug

        requester_email = self.requester_email

        verification_expires_at = self.verification_expires_at.isoformat()

        email_delivery_failed = self.email_delivery_failed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "company_display_name": company_display_name,
                "company_slug": company_slug,
                "requester_email": requester_email,
                "verification_expires_at": verification_expires_at,
                "email_delivery_failed": email_delivery_failed,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        company_display_name = d.pop("company_display_name")

        company_slug = d.pop("company_slug")

        requester_email = d.pop("requester_email")

        verification_expires_at = datetime.datetime.fromisoformat(d.pop("verification_expires_at"))

        email_delivery_failed = d.pop("email_delivery_failed")

        seller_profile_pending_claim = cls(
            id=id,
            company_display_name=company_display_name,
            company_slug=company_slug,
            requester_email=requester_email,
            verification_expires_at=verification_expires_at,
            email_delivery_failed=email_delivery_failed,
        )

        seller_profile_pending_claim.additional_properties = d
        return seller_profile_pending_claim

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
