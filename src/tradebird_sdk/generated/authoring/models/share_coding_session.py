from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ShareCodingSession")


@_attrs_define
class ShareCodingSession:
    """
    Attributes:
        shared (bool):
    """

    shared: bool

    def to_dict(self) -> dict[str, Any]:
        shared = self.shared

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "shared": shared,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        shared = d.pop("shared")

        share_coding_session = cls(
            shared=shared,
        )

        return share_coding_session
