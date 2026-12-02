from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.teaching_change_kind import TeachingChangeKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="TeachingChange")


@_attrs_define
class TeachingChange:
    """
    Attributes:
        kind (TeachingChangeKind):
        instructions (str | Unset):
    """

    kind: TeachingChangeKind
    instructions: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        instructions = self.instructions

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
            }
        )
        if instructions is not UNSET:
            field_dict["instructions"] = instructions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = TeachingChangeKind(d.pop("kind"))

        instructions = d.pop("instructions", UNSET)

        teaching_change = cls(
            kind=kind,
            instructions=instructions,
        )

        return teaching_change
