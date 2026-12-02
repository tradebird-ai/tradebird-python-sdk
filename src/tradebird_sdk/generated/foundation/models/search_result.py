from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.search_result_result_type import SearchResultResultType
from ..types import UNSET, Unset

T = TypeVar("T", bound="SearchResult")


@_attrs_define
class SearchResult:
    """
    Attributes:
        id (UUID):
        result_type (SearchResultResultType):
        title (str): Primary display name of the result.
        score (float): Relevance score (higher is better).
        source_version_id (UUID | Unset): Exact prepared knowledge version used for this result.
        snippet (str | Unset): A text snippet from the matching content.
    """

    id: UUID
    result_type: SearchResultResultType
    title: str
    score: float
    source_version_id: UUID | Unset = UNSET
    snippet: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        result_type = self.result_type.value

        title = self.title

        score = self.score

        source_version_id: str | Unset = UNSET
        if not isinstance(self.source_version_id, Unset):
            source_version_id = str(self.source_version_id)

        snippet = self.snippet

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "result_type": result_type,
                "title": title,
                "score": score,
            }
        )
        if source_version_id is not UNSET:
            field_dict["source_version_id"] = source_version_id
        if snippet is not UNSET:
            field_dict["snippet"] = snippet

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        result_type = SearchResultResultType(d.pop("result_type"))

        title = d.pop("title")

        score = d.pop("score")

        _source_version_id = d.pop("source_version_id", UNSET)
        source_version_id: UUID | Unset
        if isinstance(_source_version_id, Unset):
            source_version_id = UNSET
        else:
            source_version_id = UUID(_source_version_id)

        snippet = d.pop("snippet", UNSET)

        search_result = cls(
            id=id,
            result_type=result_type,
            title=title,
            score=score,
            source_version_id=source_version_id,
            snippet=snippet,
        )

        search_result.additional_properties = d
        return search_result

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
