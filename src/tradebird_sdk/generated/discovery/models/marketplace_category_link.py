from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.marketplace_category_root_kind import MarketplaceCategoryRootKind

if TYPE_CHECKING:
    from ..models.marketplace_visual import MarketplaceVisual


T = TypeVar("T", bound="MarketplaceCategoryLink")


@_attrs_define
class MarketplaceCategoryLink:
    """
    Attributes:
        root_kind (MarketplaceCategoryRootKind):
        concept_id (UUID):
        name (str):
        slug (str):
        url (str):
        depth (int):
        visual (MarketplaceVisual | None):
        has_children (bool):
    """

    root_kind: MarketplaceCategoryRootKind
    concept_id: UUID
    name: str
    slug: str
    url: str
    depth: int
    visual: MarketplaceVisual | None
    has_children: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.marketplace_visual import MarketplaceVisual  # noqa: PLC0415

        root_kind = self.root_kind.value

        concept_id = str(self.concept_id)

        name = self.name

        slug = self.slug

        url = self.url

        depth = self.depth

        visual: dict[str, Any] | None
        if isinstance(self.visual, MarketplaceVisual):
            visual = self.visual.to_dict()
        else:
            visual = self.visual

        has_children = self.has_children

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "rootKind": root_kind,
                "conceptId": concept_id,
                "name": name,
                "slug": slug,
                "url": url,
                "depth": depth,
                "visual": visual,
                "hasChildren": has_children,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_visual import MarketplaceVisual  # noqa: PLC0415

        d = dict(src_dict)
        root_kind = MarketplaceCategoryRootKind(d.pop("rootKind"))

        concept_id = UUID(d.pop("conceptId"))

        name = d.pop("name")

        slug = d.pop("slug")

        url = d.pop("url")

        depth = d.pop("depth")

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

        has_children = d.pop("hasChildren")

        marketplace_category_link = cls(
            root_kind=root_kind,
            concept_id=concept_id,
            name=name,
            slug=slug,
            url=url,
            depth=depth,
            visual=visual,
            has_children=has_children,
        )

        marketplace_category_link.additional_properties = d
        return marketplace_category_link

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
