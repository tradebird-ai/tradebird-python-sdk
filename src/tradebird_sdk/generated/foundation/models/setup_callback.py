from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="SetupCallback")


@_attrs_define
class SetupCallback:
    """
    Attributes:
        state (str):
        code (str):
    """

    state: str
    code: str

    def to_dict(self) -> dict[str, Any]:
        state = self.state

        code = self.code

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "state": state,
                "code": code,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        state = d.pop("state")

        code = d.pop("code")

        setup_callback = cls(
            state=state,
            code=code,
        )

        return setup_callback
