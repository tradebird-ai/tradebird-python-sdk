from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.marketplace_category_root_kind import MarketplaceCategoryRootKind

if TYPE_CHECKING:
    from ..models.marketplace_listing_commercial import MarketplaceListingCommercial
    from ..models.marketplace_listing_search_fact import MarketplaceListingSearchFact
    from ..models.marketplace_listing_search_seller import MarketplaceListingSearchSeller
    from ..models.marketplace_visual import MarketplaceVisual


T = TypeVar("T", bound="MarketplaceListingSearchResult")


@_attrs_define
class MarketplaceListingSearchResult:
    """
    Attributes:
        id (UUID):
        kind (MarketplaceCategoryRootKind):
        title (str):
        slug (str):
        url (str):
        summary (None | str):
        visual (MarketplaceVisual | None):
        seller (MarketplaceListingSearchSeller):
        facts (list[MarketplaceListingSearchFact]):
        commercial (MarketplaceListingCommercial | None):
        lead_time (None | str):
        service_area (None | str):
        matched_identifier (MarketplaceListingSearchFact | None):
    """

    id: UUID
    kind: MarketplaceCategoryRootKind
    title: str
    slug: str
    url: str
    summary: None | str
    visual: MarketplaceVisual | None
    seller: MarketplaceListingSearchSeller
    facts: list[MarketplaceListingSearchFact]
    commercial: MarketplaceListingCommercial | None
    lead_time: None | str
    service_area: None | str
    matched_identifier: MarketplaceListingSearchFact | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.marketplace_listing_commercial import (
            MarketplaceListingCommercial,  # noqa: PLC0415
        )
        from ..models.marketplace_listing_search_fact import (
            MarketplaceListingSearchFact,  # noqa: PLC0415
        )
        from ..models.marketplace_visual import MarketplaceVisual  # noqa: PLC0415

        id = str(self.id)

        kind = self.kind.value

        title = self.title

        slug = self.slug

        url = self.url

        summary: None | str
        summary = self.summary

        visual: dict[str, Any] | None
        if isinstance(self.visual, MarketplaceVisual):
            visual = self.visual.to_dict()
        else:
            visual = self.visual

        seller = self.seller.to_dict()

        facts = []
        for facts_item_data in self.facts:
            facts_item = facts_item_data.to_dict()
            facts.append(facts_item)

        commercial: dict[str, Any] | None
        if isinstance(self.commercial, MarketplaceListingCommercial):
            commercial = self.commercial.to_dict()
        else:
            commercial = self.commercial

        lead_time: None | str
        lead_time = self.lead_time

        service_area: None | str
        service_area = self.service_area

        matched_identifier: dict[str, Any] | None
        if isinstance(self.matched_identifier, MarketplaceListingSearchFact):
            matched_identifier = self.matched_identifier.to_dict()
        else:
            matched_identifier = self.matched_identifier

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "title": title,
                "slug": slug,
                "url": url,
                "summary": summary,
                "visual": visual,
                "seller": seller,
                "facts": facts,
                "commercial": commercial,
                "leadTime": lead_time,
                "serviceArea": service_area,
                "matchedIdentifier": matched_identifier,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_listing_commercial import (
            MarketplaceListingCommercial,  # noqa: PLC0415
        )
        from ..models.marketplace_listing_search_fact import (
            MarketplaceListingSearchFact,  # noqa: PLC0415
        )
        from ..models.marketplace_listing_search_seller import (
            MarketplaceListingSearchSeller,  # noqa: PLC0415
        )
        from ..models.marketplace_visual import MarketplaceVisual  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        kind = MarketplaceCategoryRootKind(d.pop("kind"))

        title = d.pop("title")

        slug = d.pop("slug")

        url = d.pop("url")

        def _parse_summary(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        summary = _parse_summary(d.pop("summary"))

        def _parse_visual(data: object) -> MarketplaceVisual | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                visual_type_0 = MarketplaceVisual.from_dict(data)

                return visual_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketplaceVisual | None, data)

        visual = _parse_visual(d.pop("visual"))

        seller = MarketplaceListingSearchSeller.from_dict(d.pop("seller"))

        facts = []
        _facts = d.pop("facts")
        for facts_item_data in _facts:
            facts_item = MarketplaceListingSearchFact.from_dict(facts_item_data)

            facts.append(facts_item)

        def _parse_commercial(data: object) -> MarketplaceListingCommercial | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                commercial_type_0 = MarketplaceListingCommercial.from_dict(data)

                return commercial_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketplaceListingCommercial | None, data)

        commercial = _parse_commercial(d.pop("commercial"))

        def _parse_lead_time(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        lead_time = _parse_lead_time(d.pop("leadTime"))

        def _parse_service_area(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        service_area = _parse_service_area(d.pop("serviceArea"))

        def _parse_matched_identifier(data: object) -> MarketplaceListingSearchFact | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                matched_identifier_type_0 = MarketplaceListingSearchFact.from_dict(data)

                return matched_identifier_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MarketplaceListingSearchFact | None, data)

        matched_identifier = _parse_matched_identifier(d.pop("matchedIdentifier"))

        marketplace_listing_search_result = cls(
            id=id,
            kind=kind,
            title=title,
            slug=slug,
            url=url,
            summary=summary,
            visual=visual,
            seller=seller,
            facts=facts,
            commercial=commercial,
            lead_time=lead_time,
            service_area=service_area,
            matched_identifier=matched_identifier,
        )

        marketplace_listing_search_result.additional_properties = d
        return marketplace_listing_search_result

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
