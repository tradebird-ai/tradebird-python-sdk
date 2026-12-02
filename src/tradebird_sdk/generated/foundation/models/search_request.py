from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.search_request_result_types_item import SearchRequestResultTypesItem
from ..types import UNSET, Unset

T = TypeVar("T", bound="SearchRequest")


@_attrs_define
class SearchRequest:
    """
    Attributes:
        query (str): The search query text.
        result_types (list[SearchRequestResultTypesItem] | Unset): Optional filter — only return results of these types.
        limit (int | Unset): Maximum number of results to return. Default: 20.
    """

    query: str
    result_types: list[SearchRequestResultTypesItem] | Unset = UNSET
    limit: int | Unset = 20
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        query = self.query

        result_types: list[str] | Unset = UNSET
        if not isinstance(self.result_types, Unset):
            result_types = []
            for result_types_item_data in self.result_types:
                result_types_item = result_types_item_data.value
                result_types.append(result_types_item)

        limit = self.limit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "query": query,
            }
        )
        if result_types is not UNSET:
            field_dict["result_types"] = result_types
        if limit is not UNSET:
            field_dict["limit"] = limit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        query = d.pop("query")

        _result_types = d.pop("result_types", UNSET)
        result_types: list[SearchRequestResultTypesItem] | Unset = UNSET
        if _result_types is not UNSET:
            result_types = []
            for result_types_item_data in _result_types:
                result_types_item = SearchRequestResultTypesItem(result_types_item_data)

                result_types.append(result_types_item)

        limit = d.pop("limit", UNSET)

        search_request = cls(
            query=query,
            result_types=result_types,
            limit=limit,
        )

        search_request.additional_properties = d
        return search_request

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
