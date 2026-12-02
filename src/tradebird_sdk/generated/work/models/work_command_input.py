from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="WorkCommandInput")


@_attrs_define
class WorkCommandInput:
    """
    Attributes:
        key (str):
        script (str):
        image (str):
    """

    key: str
    script: str
    image: str

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        script = self.script

        image = self.image

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "script": script,
                "image": image,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        script = d.pop("script")

        image = d.pop("image")

        work_command_input = cls(
            key=key,
            script=script,
            image=image,
        )

        return work_command_input
