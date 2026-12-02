from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="WorkInspectionActions")


@_attrs_define
class WorkInspectionActions:
    """
    Attributes:
        stop (bool):
        continue_ (bool):
        update (bool):
    """

    stop: bool
    continue_: bool
    update: bool

    def to_dict(self) -> dict[str, Any]:
        stop = self.stop

        continue_ = self.continue_

        update = self.update

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "stop": stop,
                "continue": continue_,
                "update": update,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        stop = d.pop("stop")

        continue_ = d.pop("continue")

        update = d.pop("update")

        work_inspection_actions = cls(
            stop=stop,
            continue_=continue_,
            update=update,
        )

        return work_inspection_actions
