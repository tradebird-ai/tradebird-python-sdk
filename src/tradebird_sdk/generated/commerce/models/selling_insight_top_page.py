from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="SellingInsightTopPage")


@_attrs_define
class SellingInsightTopPage:
    """
    Attributes:
        id (UUID):
        title (str):
        path (str):
        document_type (str):
        views (int):
    """

    id: UUID
    title: str
    path: str
    document_type: str
    views: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        title = self.title

        path = self.path

        document_type = self.document_type

        views = self.views

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "title": title,
                "path": path,
                "document_type": document_type,
                "views": views,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        title = d.pop("title")

        path = d.pop("path")

        document_type = d.pop("document_type")

        views = d.pop("views")

        selling_insight_top_page = cls(
            id=id,
            title=title,
            path=path,
            document_type=document_type,
            views=views,
        )

        selling_insight_top_page.additional_properties = d
        return selling_insight_top_page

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
