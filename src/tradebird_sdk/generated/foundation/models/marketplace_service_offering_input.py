from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.marketplace_service_offering_input_kind import MarketplaceServiceOfferingInputKind

T = TypeVar("T", bound="MarketplaceServiceOfferingInput")


@_attrs_define
class MarketplaceServiceOfferingInput:
    """
    Attributes:
        kind (MarketplaceServiceOfferingInputKind):
        listing_id (UUID):
    """

    kind: MarketplaceServiceOfferingInputKind
    listing_id: UUID

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        listing_id = str(self.listing_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "listing_id": listing_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = MarketplaceServiceOfferingInputKind(d.pop("kind"))

        listing_id = UUID(d.pop("listing_id"))

        marketplace_service_offering_input = cls(
            kind=kind,
            listing_id=listing_id,
        )

        return marketplace_service_offering_input
