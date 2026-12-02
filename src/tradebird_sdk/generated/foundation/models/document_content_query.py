from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="DocumentContentQuery")


@_attrs_define
class DocumentContentQuery:
    """
    Attributes:
        offset (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 16000.
    """

    offset: int | Unset = 0
    limit: int | Unset = 16000

    def to_dict(self) -> dict[str, Any]:
        offset = self.offset

        limit = self.limit

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if offset is not UNSET:
            field_dict["offset"] = offset
        if limit is not UNSET:
            field_dict["limit"] = limit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        offset = d.pop("offset", UNSET)

        limit = d.pop("limit", UNSET)

        document_content_query = cls(
            offset=offset,
            limit=limit,
        )

        return document_content_query
