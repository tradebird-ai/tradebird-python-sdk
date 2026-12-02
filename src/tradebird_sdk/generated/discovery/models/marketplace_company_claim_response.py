from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.marketplace_company_claim import MarketplaceCompanyClaim


T = TypeVar("T", bound="MarketplaceCompanyClaimResponse")


@_attrs_define
class MarketplaceCompanyClaimResponse:
    """
    Attributes:
        claim (MarketplaceCompanyClaim):
    """

    claim: MarketplaceCompanyClaim
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        claim = self.claim.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "claim": claim,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_company_claim import MarketplaceCompanyClaim  # noqa: PLC0415

        d = dict(src_dict)
        claim = MarketplaceCompanyClaim.from_dict(d.pop("claim"))

        marketplace_company_claim_response = cls(
            claim=claim,
        )

        marketplace_company_claim_response.additional_properties = d
        return marketplace_company_claim_response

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
