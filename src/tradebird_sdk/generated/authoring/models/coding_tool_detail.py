from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.coding_tool_detail_state import CodingToolDetailState

T = TypeVar("T", bound="CodingToolDetail")


@_attrs_define
class CodingToolDetail:
    """
    Attributes:
        id (str):
        name (str):
        input_ (str):
        output (str):
        state (CodingToolDetailState):
        truncated (bool):
    """

    id: str
    name: str
    input_: str
    output: str
    state: CodingToolDetailState
    truncated: bool

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        input_ = self.input_

        output = self.output

        state = self.state.value

        truncated = self.truncated

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "input": input_,
                "output": output,
                "state": state,
                "truncated": truncated,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        input_ = d.pop("input")

        output = d.pop("output")

        state = CodingToolDetailState(d.pop("state"))

        truncated = d.pop("truncated")

        coding_tool_detail = cls(
            id=id,
            name=name,
            input_=input_,
            output=output,
            state=state,
            truncated=truncated,
        )

        return coding_tool_detail
