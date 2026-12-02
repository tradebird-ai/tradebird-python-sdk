from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.marketplace_search_suggestion_kind import MarketplaceSearchSuggestionKind

if TYPE_CHECKING:
    from ..models.marketplace_visual import MarketplaceVisual


T = TypeVar("T", bound="MarketplaceSearchSuggestion")


@_attrs_define
class MarketplaceSearchSuggestion:
    """
    Attributes:
        kind (MarketplaceSearchSuggestionKind):
        label (str):
        url (str):
        visual (MarketplaceVisual | None):
    """

    kind: MarketplaceSearchSuggestionKind
    label: str
    url: str
    visual: MarketplaceVisual | None
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.marketplace_visual import MarketplaceVisual  # noqa: PLC0415

        kind = self.kind.value

        label = self.label

        url = self.url

        visual: dict[str, Any] | None
        if isinstance(self.visual, MarketplaceVisual):
            visual = self.visual.to_dict()
        else:
            visual = self.visual

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
                "label": label,
                "url": url,
                "visual": visual,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_visual import MarketplaceVisual  # noqa: PLC0415

        d = dict(src_dict)
        kind = MarketplaceSearchSuggestionKind(d.pop("kind"))

        label = d.pop("label")

        url = d.pop("url")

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

        marketplace_search_suggestion = cls(
            kind=kind,
            label=label,
            url=url,
            visual=visual,
        )

        marketplace_search_suggestion.additional_properties = d
        return marketplace_search_suggestion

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
