from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="MarketplaceCompanyRemovalCreate")


@_attrs_define
class MarketplaceCompanyRemovalCreate:
    """
    Attributes:
        requester_name (str):
        requester_email (str):
    """

    requester_name: str
    requester_email: str

    def to_dict(self) -> dict[str, Any]:
        requester_name = self.requester_name

        requester_email = self.requester_email

        field_dict: dict[str, Any] = {}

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

        marketplace_company_removal_create = cls(
            requester_name=requester_name,
            requester_email=requester_email,
        )

        return marketplace_company_removal_create
