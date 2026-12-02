from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkSourceRequest")


@_attrs_define
class WorkSourceRequest:
    """
    Attributes:
        binding_key (str):
        query (str | Unset):
    """

    binding_key: str
    query: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        binding_key = self.binding_key

        query = self.query

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "binding_key": binding_key,
            }
        )
        if query is not UNSET:
            field_dict["query"] = query

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        binding_key = d.pop("binding_key")

        query = d.pop("query", UNSET)

        work_source_request = cls(
            binding_key=binding_key,
            query=query,
        )

        return work_source_request
