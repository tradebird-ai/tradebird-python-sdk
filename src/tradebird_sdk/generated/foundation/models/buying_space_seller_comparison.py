from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.buying_space_seller_comparison_object import BuyingSpaceSellerComparisonObject

T = TypeVar("T", bound="BuyingSpaceSellerComparison")


@_attrs_define
class BuyingSpaceSellerComparison:
    """
    Attributes:
        object_ (BuyingSpaceSellerComparisonObject):
        knowledge_id (UUID):
        title (str):
        summary (str):
        body_markdown (str):
        updated_at (datetime.datetime):
    """

    object_: BuyingSpaceSellerComparisonObject
    knowledge_id: UUID
    title: str
    summary: str
    body_markdown: str
    updated_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        knowledge_id = str(self.knowledge_id)

        title = self.title

        summary = self.summary

        body_markdown = self.body_markdown

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "knowledge_id": knowledge_id,
                "title": title,
                "summary": summary,
                "body_markdown": body_markdown,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = BuyingSpaceSellerComparisonObject(d.pop("object"))

        knowledge_id = UUID(d.pop("knowledge_id"))

        title = d.pop("title")

        summary = d.pop("summary")

        body_markdown = d.pop("body_markdown")

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        buying_space_seller_comparison = cls(
            object_=object_,
            knowledge_id=knowledge_id,
            title=title,
            summary=summary,
            body_markdown=body_markdown,
            updated_at=updated_at,
        )

        buying_space_seller_comparison.additional_properties = d
        return buying_space_seller_comparison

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
