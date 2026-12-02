from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.work_tool_activity import WorkToolActivity


T = TypeVar("T", bound="WorkActivityEntry")


@_attrs_define
class WorkActivityEntry:
    """
    Attributes:
        id (UUID):
        sequence (int):
        kind (str):
        message (str):
        created_at (datetime.datetime):
        tool (WorkToolActivity | Unset): Safe tool progress with bounded outcome metadata, never raw arguments, provider
            results or credentials. It reports execution state, not authority.
        attempt_id (UUID | Unset):
        operation_id (UUID | Unset):
        request_id (UUID | Unset):
        child_id (UUID | Unset):
    """

    id: UUID
    sequence: int
    kind: str
    message: str
    created_at: datetime.datetime
    tool: WorkToolActivity | Unset = UNSET
    attempt_id: UUID | Unset = UNSET
    operation_id: UUID | Unset = UNSET
    request_id: UUID | Unset = UNSET
    child_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        sequence = self.sequence

        kind = self.kind

        message = self.message

        created_at = self.created_at.isoformat()

        tool: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tool, Unset):
            tool = self.tool.to_dict()

        attempt_id: str | Unset = UNSET
        if not isinstance(self.attempt_id, Unset):
            attempt_id = str(self.attempt_id)

        operation_id: str | Unset = UNSET
        if not isinstance(self.operation_id, Unset):
            operation_id = str(self.operation_id)

        request_id: str | Unset = UNSET
        if not isinstance(self.request_id, Unset):
            request_id = str(self.request_id)

        child_id: str | Unset = UNSET
        if not isinstance(self.child_id, Unset):
            child_id = str(self.child_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "sequence": sequence,
                "kind": kind,
                "message": message,
                "created_at": created_at,
            }
        )
        if tool is not UNSET:
            field_dict["tool"] = tool
        if attempt_id is not UNSET:
            field_dict["attempt_id"] = attempt_id
        if operation_id is not UNSET:
            field_dict["operation_id"] = operation_id
        if request_id is not UNSET:
            field_dict["request_id"] = request_id
        if child_id is not UNSET:
            field_dict["child_id"] = child_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.work_tool_activity import WorkToolActivity  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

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

        _attempt_id = d.pop("attempt_id", UNSET)
        attempt_id: UUID | Unset
        if isinstance(_attempt_id, Unset):
            attempt_id = UNSET
        else:
            attempt_id = UUID(_attempt_id)

        _operation_id = d.pop("operation_id", UNSET)
        operation_id: UUID | Unset
        if isinstance(_operation_id, Unset):
            operation_id = UNSET
        else:
            operation_id = UUID(_operation_id)

        _request_id = d.pop("request_id", UNSET)
        request_id: UUID | Unset
        if isinstance(_request_id, Unset):
            request_id = UNSET
        else:
            request_id = UUID(_request_id)

        _child_id = d.pop("child_id", UNSET)
        child_id: UUID | Unset
        if isinstance(_child_id, Unset):
            child_id = UNSET
        else:
            child_id = UUID(_child_id)

        work_activity_entry = cls(
            id=id,
            sequence=sequence,
            kind=kind,
            message=message,
            created_at=created_at,
            tool=tool,
            attempt_id=attempt_id,
            operation_id=operation_id,
            request_id=request_id,
            child_id=child_id,
        )

        return work_activity_entry
