from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.work_tool_activity import WorkToolActivity


T = TypeVar("T", bound="WorkEvent")


@_attrs_define
class WorkEvent:
    """
    Attributes:
        sequence (int):
        kind (str):
        message (str):
        created_at (datetime.datetime):
        tool (WorkToolActivity | Unset): Safe tool progress with bounded outcome metadata, never raw arguments, provider
            results or credentials. It reports execution state, not authority.
    """

    sequence: int
    kind: str
    message: str
    created_at: datetime.datetime
    tool: WorkToolActivity | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        sequence = self.sequence

        kind = self.kind

        message = self.message

        created_at = self.created_at.isoformat()

        tool: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tool, Unset):
            tool = self.tool.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "sequence": sequence,
                "kind": kind,
                "message": message,
                "created_at": created_at,
            }
        )
        if tool is not UNSET:
            field_dict["tool"] = tool

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.work_tool_activity import WorkToolActivity  # noqa: PLC0415

        d = dict(src_dict)
        sequence = d.pop("sequence")

        kind = d.pop("kind")

        message = d.pop("message")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        _tool = d.pop("tool", UNSET)
        tool: WorkToolActivity | Unset
        if isinstance(_tool, Unset):
            tool = UNSET
        else:
            tool = WorkToolActivity.from_dict(_tool)

        work_event = cls(
            sequence=sequence,
            kind=kind,
            message=message,
            created_at=created_at,
            tool=tool,
        )

        return work_event
