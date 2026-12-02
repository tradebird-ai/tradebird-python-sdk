from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.marketplace_product_offering_attachment_kind import (
    MarketplaceProductOfferingAttachmentKind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketplaceProductOfferingAttachment")


@_attrs_define
class MarketplaceProductOfferingAttachment:
    """
    Attributes:
        kind (MarketplaceProductOfferingAttachmentKind):
        listing_id (UUID):
        href (str):
        label (str):
        variant_id (UUID | Unset):
    """

    kind: MarketplaceProductOfferingAttachmentKind
    listing_id: UUID
    href: str
    label: str
    variant_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        listing_id = str(self.listing_id)

        href = self.href

        label = self.label

        variant_id: str | Unset = UNSET
        if not isinstance(self.variant_id, Unset):
            variant_id = str(self.variant_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "listing_id": listing_id,
                "href": href,
                "label": label,
            }
        )
        if variant_id is not UNSET:
            field_dict["variant_id"] = variant_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = MarketplaceProductOfferingAttachmentKind(d.pop("kind"))

        listing_id = UUID(d.pop("listing_id"))

        href = d.pop("href")

        label = d.pop("label")

        _variant_id = d.pop("variant_id", UNSET)
        variant_id: UUID | Unset
        if isinstance(_variant_id, Unset):
            variant_id = UNSET
        else:
            variant_id = UUID(_variant_id)

        marketplace_product_offering_attachment = cls(
            kind=kind,
            listing_id=listing_id,
            href=href,
            label=label,
            variant_id=variant_id,
        )

        return marketplace_product_offering_attachment
