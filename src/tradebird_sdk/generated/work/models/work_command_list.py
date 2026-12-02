from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.work_command import WorkCommand


T = TypeVar("T", bound="WorkCommandList")


@_attrs_define
class WorkCommandList:
    """
    Attributes:
        commands (list[WorkCommand]):
        resource_seconds (int | Unset): Conservative managed allocation seconds, including launch, idle and cleanup
            time. An operational estimate, not a provider charge. Increases until cleanup is confirmed.
    """

    commands: list[WorkCommand]
    resource_seconds: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        commands = []
        for commands_item_data in self.commands:
            commands_item = commands_item_data.to_dict()
            commands.append(commands_item)

        resource_seconds = self.resource_seconds

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "commands": commands,
            }
        )
        if resource_seconds is not UNSET:
            field_dict["resource_seconds"] = resource_seconds

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.work_command import WorkCommand  # noqa: PLC0415

        d = dict(src_dict)
        commands = []
        _commands = d.pop("commands")
        for commands_item_data in _commands:
            commands_item = WorkCommand.from_dict(commands_item_data)

            commands.append(commands_item)

        resource_seconds = d.pop("resource_seconds", UNSET)

        work_command_list = cls(
            commands=commands,
            resource_seconds=resource_seconds,
        )

        return work_command_list
