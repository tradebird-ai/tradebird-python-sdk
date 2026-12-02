from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.marketplace_product_offering_input import MarketplaceProductOfferingInput
    from ..models.marketplace_service_offering_input import MarketplaceServiceOfferingInput


T = TypeVar("T", bound="ApproveBuyingSpaceSellerAgentOutreachSeller")


@_attrs_define
class ApproveBuyingSpaceSellerAgentOutreachSeller:
    """
    Attributes:
        buying_space_seller_id (UUID):
        expected_route_token (str):
        message (str):
        offering (MarketplaceProductOfferingInput | MarketplaceServiceOfferingInput | Unset): Compact offering identity
            submitted when the buyer addresses a Seller.
    """

    buying_space_seller_id: UUID
    expected_route_token: str
    message: str
    offering: MarketplaceProductOfferingInput | MarketplaceServiceOfferingInput | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.marketplace_product_offering_input import (
            MarketplaceProductOfferingInput,  # noqa: PLC0415
        )

        buying_space_seller_id = str(self.buying_space_seller_id)

        expected_route_token = self.expected_route_token

        message = self.message

        offering: dict[str, Any] | Unset
        if isinstance(self.offering, Unset):
            offering = UNSET
        elif isinstance(self.offering, MarketplaceProductOfferingInput):
            offering = self.offering.to_dict()
        else:
            offering = self.offering.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "buying_space_seller_id": buying_space_seller_id,
                "expected_route_token": expected_route_token,
                "message": message,
            }
        )
        if offering is not UNSET:
            field_dict["offering"] = offering

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_product_offering_input import (
            MarketplaceProductOfferingInput,  # noqa: PLC0415
        )
        from ..models.marketplace_service_offering_input import (
            MarketplaceServiceOfferingInput,  # noqa: PLC0415
        )

        d = dict(src_dict)
        buying_space_seller_id = UUID(d.pop("buying_space_seller_id"))

        expected_route_token = d.pop("expected_route_token")

        message = d.pop("message")

        def _parse_offering(
            data: object,
        ) -> MarketplaceProductOfferingInput | MarketplaceServiceOfferingInput | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_marketplace_seller_offering_input_type_0 = (
                    MarketplaceProductOfferingInput.from_dict(data)
                )

                return componentsschemas_marketplace_seller_offering_input_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_marketplace_seller_offering_input_type_1 = (
                MarketplaceServiceOfferingInput.from_dict(data)
            )

            return componentsschemas_marketplace_seller_offering_input_type_1

        offering = _parse_offering(d.pop("offering", UNSET))

        approve_buying_space_seller_agent_outreach_seller = cls(
            buying_space_seller_id=buying_space_seller_id,
            expected_route_token=expected_route_token,
            message=message,
            offering=offering,
        )

        approve_buying_space_seller_agent_outreach_seller.additional_properties = d
        return approve_buying_space_seller_agent_outreach_seller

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
