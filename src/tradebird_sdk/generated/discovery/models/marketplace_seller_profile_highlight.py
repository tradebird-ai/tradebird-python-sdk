from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.marketplace_seller_profile_highlight_code import MarketplaceSellerProfileHighlightCode

T = TypeVar("T", bound="MarketplaceSellerProfileHighlight")


@_attrs_define
class MarketplaceSellerProfileHighlight:
    """
    Attributes:
        code (MarketplaceSellerProfileHighlightCode):
        value (str):
        source_label (str):
        source_url (None | str):
        evidence_url (None | str):
    """

    code: MarketplaceSellerProfileHighlightCode
    value: str
    source_label: str
    source_url: None | str
    evidence_url: None | str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code.value

        value = self.value

        source_label = self.source_label

        source_url: None | str
        source_url = self.source_url

        evidence_url: None | str
        evidence_url = self.evidence_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "code": code,
                "value": value,
                "sourceLabel": source_label,
                "sourceUrl": source_url,
                "evidenceUrl": evidence_url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = MarketplaceSellerProfileHighlightCode(d.pop("code"))

        value = d.pop("value")

        source_label = d.pop("sourceLabel")

        def _parse_source_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        source_url = _parse_source_url(d.pop("sourceUrl"))

        def _parse_evidence_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        evidence_url = _parse_evidence_url(d.pop("evidenceUrl"))

        marketplace_seller_profile_highlight = cls(
            code=code,
            value=value,
            source_label=source_label,
            source_url=source_url,
            evidence_url=evidence_url,
        )

        marketplace_seller_profile_highlight.additional_properties = d
        return marketplace_seller_profile_highlight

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
