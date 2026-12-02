from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="KnowledgeReplacement")


@_attrs_define
class KnowledgeReplacement:
    """
    Attributes:
        old_text (str):
        new_text (str):
        replace_all (bool):
    """

    old_text: str
    new_text: str
    replace_all: bool

    def to_dict(self) -> dict[str, Any]:
        old_text = self.old_text

        new_text = self.new_text

        replace_all = self.replace_all

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "old_text": old_text,
                "new_text": new_text,
                "replace_all": replace_all,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        old_text = d.pop("old_text")

        new_text = d.pop("new_text")

        replace_all = d.pop("replace_all")

        knowledge_replacement = cls(
            old_text=old_text,
            new_text=new_text,
            replace_all=replace_all,
        )

        return knowledge_replacement
