from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.supplier_website_entry_locale import SupplierWebsiteEntryLocale
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.supplier_website_fact import SupplierWebsiteFact


T = TypeVar("T", bound="SupplierWebsiteEntry")


@_attrs_define
class SupplierWebsiteEntry:
    """
    Attributes:
        company_id (UUID):
        company_name (str):
        company_slug (str):
        profile_url (str):
        entry_url (str):
        markdown_url (str):
        locale (SupplierWebsiteEntryLocale):
        updated_at (datetime.datetime):
        contact_available (bool):
        summary (str):
        connection_url (str):
        capabilities (list[SupplierWebsiteFact]):
        offerings (list[SupplierWebsiteFact]):
        evidence (list[SupplierWebsiteFact]):
        website_url (str | Unset):
        information_url (str | Unset): Stable index of the agent's currently published information pages. Absent when no
            public pages are published.
    """

    company_id: UUID
    company_name: str
    company_slug: str
    profile_url: str
    entry_url: str
    markdown_url: str
    locale: SupplierWebsiteEntryLocale
    updated_at: datetime.datetime
    contact_available: bool
    summary: str
    connection_url: str
    capabilities: list[SupplierWebsiteFact]
    offerings: list[SupplierWebsiteFact]
    evidence: list[SupplierWebsiteFact]
    website_url: str | Unset = UNSET
    information_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        company_id = str(self.company_id)

        company_name = self.company_name

        company_slug = self.company_slug

        profile_url = self.profile_url

        entry_url = self.entry_url

        markdown_url = self.markdown_url

        locale = self.locale.value

        updated_at = self.updated_at.isoformat()

        contact_available = self.contact_available

        summary = self.summary

        connection_url = self.connection_url

        capabilities = []
        for capabilities_item_data in self.capabilities:
            capabilities_item = capabilities_item_data.to_dict()
            capabilities.append(capabilities_item)

        offerings = []
        for offerings_item_data in self.offerings:
            offerings_item = offerings_item_data.to_dict()
            offerings.append(offerings_item)

        evidence = []
        for evidence_item_data in self.evidence:
            evidence_item = evidence_item_data.to_dict()
            evidence.append(evidence_item)

        website_url = self.website_url

        information_url = self.information_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "company_id": company_id,
                "company_name": company_name,
                "company_slug": company_slug,
                "profile_url": profile_url,
                "entry_url": entry_url,
                "markdown_url": markdown_url,
                "locale": locale,
                "updated_at": updated_at,
                "contact_available": contact_available,
                "summary": summary,
                "connection_url": connection_url,
                "capabilities": capabilities,
                "offerings": offerings,
                "evidence": evidence,
            }
        )
        if website_url is not UNSET:
            field_dict["website_url"] = website_url
        if information_url is not UNSET:
            field_dict["information_url"] = information_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.supplier_website_fact import SupplierWebsiteFact  # noqa: PLC0415

        d = dict(src_dict)
        company_id = UUID(d.pop("company_id"))

        company_name = d.pop("company_name")

        company_slug = d.pop("company_slug")

        profile_url = d.pop("profile_url")

        entry_url = d.pop("entry_url")

        markdown_url = d.pop("markdown_url")

        locale = SupplierWebsiteEntryLocale(d.pop("locale"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        contact_available = d.pop("contact_available")

        summary = d.pop("summary")

        connection_url = d.pop("connection_url")

        capabilities = []
        _capabilities = d.pop("capabilities")
        for capabilities_item_data in _capabilities:
            capabilities_item = SupplierWebsiteFact.from_dict(capabilities_item_data)

            capabilities.append(capabilities_item)

        offerings = []
        _offerings = d.pop("offerings")
        for offerings_item_data in _offerings:
            offerings_item = SupplierWebsiteFact.from_dict(offerings_item_data)

            offerings.append(offerings_item)

        evidence = []
        _evidence = d.pop("evidence")
        for evidence_item_data in _evidence:
            evidence_item = SupplierWebsiteFact.from_dict(evidence_item_data)

            evidence.append(evidence_item)

        website_url = d.pop("website_url", UNSET)

        information_url = d.pop("information_url", UNSET)

        supplier_website_entry = cls(
            company_id=company_id,
            company_name=company_name,
            company_slug=company_slug,
            profile_url=profile_url,
            entry_url=entry_url,
            markdown_url=markdown_url,
            locale=locale,
            updated_at=updated_at,
            contact_available=contact_available,
            summary=summary,
            connection_url=connection_url,
            capabilities=capabilities,
            offerings=offerings,
            evidence=evidence,
            website_url=website_url,
            information_url=information_url,
        )

        supplier_website_entry.additional_properties = d
        return supplier_website_entry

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
