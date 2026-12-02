from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="AuthoringDiff")


@_attrs_define
class AuthoringDiff:
    """
    Attributes:
        diff (str):
        truncated (bool):
    """

    diff: str
    truncated: bool

    def to_dict(self) -> dict[str, Any]:
        diff = self.diff

        truncated = self.truncated

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "diff": diff,
                "truncated": truncated,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        diff = d.pop("diff")

        truncated = d.pop("truncated")

        authoring_diff = cls(
            diff=diff,
            truncated=truncated,
        )

        return authoring_diff
