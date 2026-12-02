from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tool_call_arguments import ToolCallArguments


T = TypeVar("T", bound="ToolCall")


@_attrs_define
class ToolCall:
    """
    Attributes:
        id (str | Unset):
        name (str | Unset):
        arguments (ToolCallArguments | Unset):
        requires_confirmation (bool | Unset):
        action_kind (str | Unset):
        approval_reason (str | Unset):
    """

    id: str | Unset = UNSET
    name: str | Unset = UNSET
    arguments: ToolCallArguments | Unset = UNSET
    requires_confirmation: bool | Unset = UNSET
    action_kind: str | Unset = UNSET
    approval_reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        arguments: dict[str, Any] | Unset = UNSET
        if not isinstance(self.arguments, Unset):
            arguments = self.arguments.to_dict()

        requires_confirmation = self.requires_confirmation

        action_kind = self.action_kind

        approval_reason = self.approval_reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if arguments is not UNSET:
            field_dict["arguments"] = arguments
        if requires_confirmation is not UNSET:
            field_dict["requires_confirmation"] = requires_confirmation
        if action_kind is not UNSET:
            field_dict["action_kind"] = action_kind
        if approval_reason is not UNSET:
            field_dict["approval_reason"] = approval_reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tool_call_arguments import ToolCallArguments  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        _arguments = d.pop("arguments", UNSET)
        arguments: ToolCallArguments | Unset
        if isinstance(_arguments, Unset):
            arguments = UNSET
        else:
            arguments = ToolCallArguments.from_dict(_arguments)

        requires_confirmation = d.pop("requires_confirmation", UNSET)

        action_kind = d.pop("action_kind", UNSET)

        approval_reason = d.pop("approval_reason", UNSET)

        tool_call = cls(
            id=id,
            name=name,
            arguments=arguments,
            requires_confirmation=requires_confirmation,
            action_kind=action_kind,
            approval_reason=approval_reason,
        )

        tool_call.additional_properties = d
        return tool_call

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
