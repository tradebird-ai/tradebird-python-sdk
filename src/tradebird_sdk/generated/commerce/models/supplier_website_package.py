from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.supplier_website_mode import SupplierWebsiteMode

if TYPE_CHECKING:
    from ..models.supplier_website_entry import SupplierWebsiteEntry


T = TypeVar("T", bound="SupplierWebsitePackage")


@_attrs_define
class SupplierWebsitePackage:
    """
    Attributes:
        entry (SupplierWebsiteEntry):
        mode (SupplierWebsiteMode): Install-code presentation only. Does not publish, disable the agent, install
            anything or grant inquiry authority.
        discovery_url (str): Information-first presentation of the public entry; not an authorization boundary.
        footer_html (str):
        card_html (str):
        action_label (str):
        description (str):
        attribution (str):
        badge_html (str):
        contact_html (str):
        llms_section (str):
        llms_file (str):
        version (str):
    """

    entry: SupplierWebsiteEntry
    mode: SupplierWebsiteMode
    discovery_url: str
    footer_html: str
    card_html: str
    action_label: str
    description: str
    attribution: str
    badge_html: str
    contact_html: str
    llms_section: str
    llms_file: str
    version: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        entry = self.entry.to_dict()

        mode = self.mode.value

        discovery_url = self.discovery_url

        footer_html = self.footer_html

        card_html = self.card_html

        action_label = self.action_label

        description = self.description

        attribution = self.attribution

        badge_html = self.badge_html

        contact_html = self.contact_html

        llms_section = self.llms_section

        llms_file = self.llms_file

        version = self.version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "entry": entry,
                "mode": mode,
                "discovery_url": discovery_url,
                "footer_html": footer_html,
                "card_html": card_html,
                "action_label": action_label,
                "description": description,
                "attribution": attribution,
                "badge_html": badge_html,
                "contact_html": contact_html,
                "llms_section": llms_section,
                "llms_file": llms_file,
                "version": version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.supplier_website_entry import SupplierWebsiteEntry  # noqa: PLC0415

        d = dict(src_dict)
        entry = SupplierWebsiteEntry.from_dict(d.pop("entry"))

        mode = SupplierWebsiteMode(d.pop("mode"))

        discovery_url = d.pop("discovery_url")

        footer_html = d.pop("footer_html")

        card_html = d.pop("card_html")

        action_label = d.pop("action_label")

        description = d.pop("description")

        attribution = d.pop("attribution")

        badge_html = d.pop("badge_html")

        contact_html = d.pop("contact_html")

        llms_section = d.pop("llms_section")

        llms_file = d.pop("llms_file")

        version = d.pop("version")

        supplier_website_package = cls(
            entry=entry,
            mode=mode,
            discovery_url=discovery_url,
            footer_html=footer_html,
            card_html=card_html,
            action_label=action_label,
            description=description,
            attribution=attribution,
            badge_html=badge_html,
            contact_html=contact_html,
            llms_section=llms_section,
            llms_file=llms_file,
            version=version,
        )

        supplier_website_package.additional_properties = d
        return supplier_website_package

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
