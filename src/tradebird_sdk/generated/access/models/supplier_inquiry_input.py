from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.supplier_website_source import SupplierWebsiteSource
from ..types import UNSET, Unset

T = TypeVar("T", bound="SupplierInquiryInput")


@_attrs_define
class SupplierInquiryInput:
    """
    Attributes:
        company_slug (str):
        message (str):
        request_key (str):
        share_contact (bool | Unset): Explicitly share the originating buyer contact. Chat alone never creates a lead.
        website_source (SupplierWebsiteSource | Unset): Unverified origin hint. Never identity or authority, and not
            proof of provider attribution.
    """

    company_slug: str
    message: str
    request_key: str
    share_contact: bool | Unset = UNSET
    website_source: SupplierWebsiteSource | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        company_slug = self.company_slug

        message = self.message

        request_key = self.request_key

        share_contact = self.share_contact

        website_source: str | Unset = UNSET
        if not isinstance(self.website_source, Unset):
            website_source = self.website_source.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "company_slug": company_slug,
                "message": message,
                "request_key": request_key,
            }
        )
        if share_contact is not UNSET:
            field_dict["share_contact"] = share_contact
        if website_source is not UNSET:
            field_dict["website_source"] = website_source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        company_slug = d.pop("company_slug")

        message = d.pop("message")

        request_key = d.pop("request_key")

        share_contact = d.pop("share_contact", UNSET)

        _website_source = d.pop("website_source", UNSET)
        website_source: SupplierWebsiteSource | Unset
        if isinstance(_website_source, Unset):
            website_source = UNSET
        else:
            website_source = SupplierWebsiteSource(_website_source)

        supplier_inquiry_input = cls(
            company_slug=company_slug,
            message=message,
            request_key=request_key,
            share_contact=share_contact,
            website_source=website_source,
        )

        return supplier_inquiry_input
