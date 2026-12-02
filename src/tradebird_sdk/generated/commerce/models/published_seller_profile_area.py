from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.published_seller_profile_area_family_concept import (
        PublishedSellerProfileAreaFamilyConcept,
    )


T = TypeVar("T", bound="PublishedSellerProfileArea")


@_attrs_define
class PublishedSellerProfileArea:
    """
    Attributes:
        id (UUID):
        name (str):
        summary (str):
        key_details (list[str]):
        sort_order (int):
        family_concepts (list[PublishedSellerProfileAreaFamilyConcept] | Unset):
        media_id (UUID | Unset):
        source_url (str | Unset):
    """

    id: UUID
    name: str
    summary: str
    key_details: list[str]
    sort_order: int
    family_concepts: list[PublishedSellerProfileAreaFamilyConcept] | Unset = UNSET
    media_id: UUID | Unset = UNSET
    source_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        summary = self.summary

        key_details = self.key_details

        sort_order = self.sort_order

        family_concepts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.family_concepts, Unset):
            family_concepts = []
            for family_concepts_item_data in self.family_concepts:
                family_concepts_item = family_concepts_item_data.to_dict()
                family_concepts.append(family_concepts_item)

        media_id: str | Unset = UNSET
        if not isinstance(self.media_id, Unset):
            media_id = str(self.media_id)

        source_url = self.source_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "name": name,
                "summary": summary,
                "key_details": key_details,
                "sort_order": sort_order,
            }
        )
        if family_concepts is not UNSET:
            field_dict["family_concepts"] = family_concepts
        if media_id is not UNSET:
            field_dict["media_id"] = media_id
        if source_url is not UNSET:
            field_dict["source_url"] = source_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.published_seller_profile_area_family_concept import (
            PublishedSellerProfileAreaFamilyConcept,  # noqa: PLC0415
        )

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        summary = d.pop("summary")

        key_details = cast(list[str], d.pop("key_details"))

        sort_order = d.pop("sort_order")

        _family_concepts = d.pop("family_concepts", UNSET)
        family_concepts: list[PublishedSellerProfileAreaFamilyConcept] | Unset = UNSET
        if _family_concepts is not UNSET:
            family_concepts = []
            for family_concepts_item_data in _family_concepts:
                family_concepts_item = PublishedSellerProfileAreaFamilyConcept.from_dict(
                    family_concepts_item_data
                )

                family_concepts.append(family_concepts_item)

        _media_id = d.pop("media_id", UNSET)
        media_id: UUID | Unset
        if isinstance(_media_id, Unset):
            media_id = UNSET
        else:
            media_id = UUID(_media_id)

        source_url = d.pop("source_url", UNSET)

        published_seller_profile_area = cls(
            id=id,
            name=name,
            summary=summary,
            key_details=key_details,
            sort_order=sort_order,
            family_concepts=family_concepts,
            media_id=media_id,
            source_url=source_url,
        )

        published_seller_profile_area.additional_properties = d
        return published_seller_profile_area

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
