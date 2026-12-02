from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ResearchInput")


@_attrs_define
class ResearchInput:
    """
    Attributes:
        brief (str):
        urls (list[str]):
        file_ids (list[UUID] | Unset): Immutable files belonging to the parent task, explicitly proposed for public
            disclosure.
    """

    brief: str
    urls: list[str]
    file_ids: list[UUID] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        brief = self.brief

        urls = self.urls

        file_ids: list[str] | Unset = UNSET
        if not isinstance(self.file_ids, Unset):
            file_ids = []
            for file_ids_item_data in self.file_ids:
                file_ids_item = str(file_ids_item_data)
                file_ids.append(file_ids_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "brief": brief,
                "urls": urls,
            }
        )
        if file_ids is not UNSET:
            field_dict["file_ids"] = file_ids

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        brief = d.pop("brief")

        urls = cast(list[str], d.pop("urls"))

        _file_ids = d.pop("file_ids", UNSET)
        file_ids: list[UUID] | Unset = UNSET
        if _file_ids is not UNSET:
            file_ids = []
            for file_ids_item_data in _file_ids:
                file_ids_item = UUID(file_ids_item_data)

                file_ids.append(file_ids_item)

        research_input = cls(
            brief=brief,
            urls=urls,
            file_ids=file_ids,
        )

        return research_input
