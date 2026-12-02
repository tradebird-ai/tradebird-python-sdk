from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.marketplace_service_offering_attachment_kind import (
    MarketplaceServiceOfferingAttachmentKind,
)

T = TypeVar("T", bound="MarketplaceServiceOfferingAttachment")


@_attrs_define
class MarketplaceServiceOfferingAttachment:
    """
    Attributes:
        kind (MarketplaceServiceOfferingAttachmentKind):
        listing_id (UUID):
        href (str):
        label (str):
    """

    kind: MarketplaceServiceOfferingAttachmentKind
    listing_id: UUID
    href: str
    label: str

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        listing_id = str(self.listing_id)

        href = self.href

        label = self.label

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "listing_id": listing_id,
                "href": href,
                "label": label,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = MarketplaceServiceOfferingAttachmentKind(d.pop("kind"))

        listing_id = UUID(d.pop("listing_id"))

        href = d.pop("href")

        label = d.pop("label")

        marketplace_service_offering_attachment = cls(
            kind=kind,
            listing_id=listing_id,
            href=href,
            label=label,
        )

        return marketplace_service_offering_attachment
