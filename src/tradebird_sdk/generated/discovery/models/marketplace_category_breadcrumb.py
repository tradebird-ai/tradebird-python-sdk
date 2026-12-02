from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.marketplace_category_root_kind import MarketplaceCategoryRootKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="MarketplaceCategoryBreadcrumb")


@_attrs_define
class MarketplaceCategoryBreadcrumb:
    """
    Attributes:
        name (str):
        url (str):
        root_kind (MarketplaceCategoryRootKind):
        concept_id (UUID | Unset):
    """

    name: str
    url: str
    root_kind: MarketplaceCategoryRootKind
    concept_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        url = self.url

        root_kind = self.root_kind.value

        concept_id: str | Unset = UNSET
        if not isinstance(self.concept_id, Unset):
            concept_id = str(self.concept_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
                "url": url,
                "rootKind": root_kind,
            }
        )
        if concept_id is not UNSET:
            field_dict["conceptId"] = concept_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        url = d.pop("url")

        root_kind = MarketplaceCategoryRootKind(d.pop("rootKind"))

        _concept_id = d.pop("conceptId", UNSET)
        concept_id: UUID | Unset
        if isinstance(_concept_id, Unset):
            concept_id = UNSET
        else:
            concept_id = UUID(_concept_id)

        marketplace_category_breadcrumb = cls(
            name=name,
            url=url,
            root_kind=root_kind,
            concept_id=concept_id,
        )

        marketplace_category_breadcrumb.additional_properties = d
        return marketplace_category_breadcrumb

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
