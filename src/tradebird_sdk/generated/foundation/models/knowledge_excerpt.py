from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="KnowledgeExcerpt")


@_attrs_define
class KnowledgeExcerpt:
    """
    Attributes:
        chunk_index (int):
        text (str):
        rank (float):
    """

    chunk_index: int
    text: str
    rank: float

    def to_dict(self) -> dict[str, Any]:
        chunk_index = self.chunk_index

        text = self.text

        rank = self.rank

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "chunk_index": chunk_index,
                "text": text,
                "rank": rank,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        chunk_index = d.pop("chunk_index")

        text = d.pop("text")

        rank = d.pop("rank")

        knowledge_excerpt = cls(
            chunk_index=chunk_index,
            text=text,
            rank=rank,
        )

        return knowledge_excerpt
