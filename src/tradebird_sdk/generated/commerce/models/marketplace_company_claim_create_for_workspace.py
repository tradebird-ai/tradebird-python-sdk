from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="MarketplaceCompanyClaimCreateForWorkspace")


@_attrs_define
class MarketplaceCompanyClaimCreateForWorkspace:
    """
    Attributes:
        company_slug (str):
        requester_name (str):
        requester_email (str):
    """

    company_slug: str
    requester_name: str
    requester_email: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        company_slug = self.company_slug

        requester_name = self.requester_name

        requester_email = self.requester_email

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "companySlug": company_slug,
                "requesterName": requester_name,
                "requesterEmail": requester_email,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        company_slug = d.pop("companySlug")

        requester_name = d.pop("requesterName")

        requester_email = d.pop("requesterEmail")

        marketplace_company_claim_create_for_workspace = cls(
            company_slug=company_slug,
            requester_name=requester_name,
            requester_email=requester_email,
        )

        marketplace_company_claim_create_for_workspace.additional_properties = d
        return marketplace_company_claim_create_for_workspace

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
