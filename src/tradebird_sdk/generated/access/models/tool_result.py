from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tool_result_result import ToolResultResult


T = TypeVar("T", bound="ToolResult")


@_attrs_define
class ToolResult:
    """
    Attributes:
        tool_call_id (str | Unset):
        result (ToolResultResult | Unset):
        is_error (bool | Unset):
    """

    tool_call_id: str | Unset = UNSET
    result: ToolResultResult | Unset = UNSET
    is_error: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        tool_call_id = self.tool_call_id

        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()

        is_error = self.is_error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if tool_call_id is not UNSET:
            field_dict["tool_call_id"] = tool_call_id
        if result is not UNSET:
            field_dict["result"] = result
        if is_error is not UNSET:
            field_dict["is_error"] = is_error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tool_result_result import ToolResultResult  # noqa: PLC0415

        d = dict(src_dict)
        tool_call_id = d.pop("tool_call_id", UNSET)

        _result = d.pop("result", UNSET)
        result: ToolResultResult | Unset
        if isinstance(_result, Unset):
            result = UNSET
        else:
            result = ToolResultResult.from_dict(_result)

        is_error = d.pop("is_error", UNSET)

        tool_result = cls(
            tool_call_id=tool_call_id,
            result=result,
            is_error=is_error,
        )

        tool_result.additional_properties = d
        return tool_result

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
