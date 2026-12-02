from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="AgentKnowledgeRead")


@_attrs_define
class AgentKnowledgeRead:
    """Authoring preview reads one binding from the stored revision. Omitting query reads bounded content; query performs
    authorized hybrid retrieval over that exact ready version.

        Attributes:
            binding (str):
            query (str | Unset):
    """

    binding: str
    query: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        binding = self.binding

        query = self.query

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "binding": binding,
            }
        )
        if query is not UNSET:
            field_dict["query"] = query

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        binding = d.pop("binding")

        query = d.pop("query", UNSET)

        agent_knowledge_read = cls(
            binding=binding,
            query=query,
        )

        return agent_knowledge_read
