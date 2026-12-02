from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="MarketplaceCompanyClaimCreate")


@_attrs_define
class MarketplaceCompanyClaimCreate:
    """
    Attributes:
        requester_name (str):
        requester_email (str):
    """

    requester_name: str
    requester_email: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        requester_name = self.requester_name

        requester_email = self.requester_email

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "requesterName": requester_name,
                "requesterEmail": requester_email,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        requester_name = d.pop("requesterName")

        requester_email = d.pop("requesterEmail")

        marketplace_company_claim_create = cls(
            requester_name=requester_name,
            requester_email=requester_email,
        )

        marketplace_company_claim_create.additional_properties = d
        return marketplace_company_claim_create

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
