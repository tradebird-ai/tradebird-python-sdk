from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.published_seller_profile_area_family_concept_root_kind import (
    PublishedSellerProfileAreaFamilyConceptRootKind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PublishedSellerProfileAreaFamilyConcept")


@_attrs_define
class PublishedSellerProfileAreaFamilyConcept:
    """
    Attributes:
        id (UUID):
        root_kind (PublishedSellerProfileAreaFamilyConceptRootKind):
        name (str):
        source_path (list[str]):
        sort_order (int):
        media_id (UUID | Unset):
        source_url (str | Unset):
    """

    id: UUID
    root_kind: PublishedSellerProfileAreaFamilyConceptRootKind
    name: str
    source_path: list[str]
    sort_order: int
    media_id: UUID | Unset = UNSET
    source_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        root_kind = self.root_kind.value

        name = self.name

        source_path = self.source_path

        sort_order = self.sort_order

        media_id: str | Unset = UNSET
        if not isinstance(self.media_id, Unset):
            media_id = str(self.media_id)

        source_url = self.source_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "root_kind": root_kind,
                "name": name,
                "source_path": source_path,
                "sort_order": sort_order,
            }
        )
        if media_id is not UNSET:
            field_dict["media_id"] = media_id
        if source_url is not UNSET:
            field_dict["source_url"] = source_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        root_kind = PublishedSellerProfileAreaFamilyConceptRootKind(d.pop("root_kind"))

        name = d.pop("name")

        source_path = cast(list[str], d.pop("source_path"))

        sort_order = d.pop("sort_order")

        _media_id = d.pop("media_id", UNSET)
        media_id: UUID | Unset
        if isinstance(_media_id, Unset):
            media_id = UNSET
        else:
            media_id = UUID(_media_id)

        source_url = d.pop("source_url", UNSET)

        published_seller_profile_area_family_concept = cls(
            id=id,
            root_kind=root_kind,
            name=name,
            source_path=source_path,
            sort_order=sort_order,
            media_id=media_id,
            source_url=source_url,
        )

        published_seller_profile_area_family_concept.additional_properties = d
        return published_seller_profile_area_family_concept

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
