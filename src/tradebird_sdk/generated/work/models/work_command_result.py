from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.work_command_result_termination_reason import WorkCommandResultTerminationReason
from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkCommandResult")


@_attrs_define
class WorkCommandResult:
    """
    Attributes:
        exit_code (int):
        output (str):
        truncated (bool):
        termination_reason (WorkCommandResultTerminationReason | Unset): Confirmed supervisor reason for interruption.
            Absent for normal exits or unknown legacy interruptions.
    """

    exit_code: int
    output: str
    truncated: bool
    termination_reason: WorkCommandResultTerminationReason | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        exit_code = self.exit_code

        output = self.output

        truncated = self.truncated

        termination_reason: str | Unset = UNSET
        if not isinstance(self.termination_reason, Unset):
            termination_reason = self.termination_reason.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "exit_code": exit_code,
                "output": output,
                "truncated": truncated,
            }
        )
        if termination_reason is not UNSET:
            field_dict["termination_reason"] = termination_reason

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        exit_code = d.pop("exit_code")

        output = d.pop("output")

        truncated = d.pop("truncated")

        _termination_reason = d.pop("termination_reason", UNSET)
        termination_reason: WorkCommandResultTerminationReason | Unset
        if isinstance(_termination_reason, Unset):
            termination_reason = UNSET
        else:
            termination_reason = WorkCommandResultTerminationReason(_termination_reason)

        work_command_result = cls(
            exit_code=exit_code,
            output=output,
            truncated=truncated,
            termination_reason=termination_reason,
        )

        return work_command_result
