from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="WorkUpdate")


@_attrs_define
class WorkUpdate:
    """
    Attributes:
        sequence (int):
        text (str):
    """

    sequence: int
    text: str

    def to_dict(self) -> dict[str, Any]:
        sequence = self.sequence

        text = self.text

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "sequence": sequence,
                "text": text,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        sequence = d.pop("sequence")

        text = d.pop("text")

        work_update = cls(
            sequence=sequence,
            text=text,
        )

        return work_update
