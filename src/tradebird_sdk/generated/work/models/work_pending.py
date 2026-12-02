from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.work_pending_kind import WorkPendingKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkPending")


@_attrs_define
class WorkPending:
    """
    Attributes:
        id (UUID):
        kind (WorkPendingKind):
        prompt (str):
        connection_setup_id (UUID | Unset): Open the corresponding Tradebird connection setup page to complete secure
            consent. The task resumes from verified status, not a text answer.
        required (bool | Unset):
        operation_id (UUID | Unset):
    """

    id: UUID
    kind: WorkPendingKind
    prompt: str
    connection_setup_id: UUID | Unset = UNSET
    required: bool | Unset = UNSET
    operation_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        kind = self.kind.value

        prompt = self.prompt

        connection_setup_id: str | Unset = UNSET
        if not isinstance(self.connection_setup_id, Unset):
            connection_setup_id = str(self.connection_setup_id)

        required = self.required

        operation_id: str | Unset = UNSET
        if not isinstance(self.operation_id, Unset):
            operation_id = str(self.operation_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "prompt": prompt,
            }
        )
        if connection_setup_id is not UNSET:
            field_dict["connection_setup_id"] = connection_setup_id
        if required is not UNSET:
            field_dict["required"] = required
        if operation_id is not UNSET:
            field_dict["operation_id"] = operation_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        kind = WorkPendingKind(d.pop("kind"))

        prompt = d.pop("prompt")

        _connection_setup_id = d.pop("connection_setup_id", UNSET)
        connection_setup_id: UUID | Unset
        if isinstance(_connection_setup_id, Unset):
            connection_setup_id = UNSET
        else:
            connection_setup_id = UUID(_connection_setup_id)

        required = d.pop("required", UNSET)

        _operation_id = d.pop("operation_id", UNSET)
        operation_id: UUID | Unset
        if isinstance(_operation_id, Unset):
            operation_id = UNSET
        else:
            operation_id = UUID(_operation_id)

        work_pending = cls(
            id=id,
            kind=kind,
            prompt=prompt,
            connection_setup_id=connection_setup_id,
            required=required,
            operation_id=operation_id,
        )

        return work_pending
