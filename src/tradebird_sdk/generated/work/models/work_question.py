from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.work_question_kind import WorkQuestionKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkQuestion")


@_attrs_define
class WorkQuestion:
    """
    Attributes:
        kind (WorkQuestionKind):
        prompt (str):
        connection_setup_id (UUID | Unset): Required for connection questions. Setup must belong to the requesting
            person. Only verified setup status can resolve this request; free-text responses are rejected.
        required (bool | Unset): Defaults to true. Optional clarification does not prevent completion.
        asynchronous (bool | Unset): Set by the service for requests created without suspending work.
        operation_id (UUID | Unset):
    """

    kind: WorkQuestionKind
    prompt: str
    connection_setup_id: UUID | Unset = UNSET
    required: bool | Unset = UNSET
    asynchronous: bool | Unset = UNSET
    operation_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        prompt = self.prompt

        connection_setup_id: str | Unset = UNSET
        if not isinstance(self.connection_setup_id, Unset):
            connection_setup_id = str(self.connection_setup_id)

        required = self.required

        asynchronous = self.asynchronous

        operation_id: str | Unset = UNSET
        if not isinstance(self.operation_id, Unset):
            operation_id = str(self.operation_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "prompt": prompt,
            }
        )
        if connection_setup_id is not UNSET:
            field_dict["connection_setup_id"] = connection_setup_id
        if required is not UNSET:
            field_dict["required"] = required
        if asynchronous is not UNSET:
            field_dict["asynchronous"] = asynchronous
        if operation_id is not UNSET:
            field_dict["operation_id"] = operation_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = WorkQuestionKind(d.pop("kind"))

        prompt = d.pop("prompt")

        _connection_setup_id = d.pop("connection_setup_id", UNSET)
        connection_setup_id: UUID | Unset
        if isinstance(_connection_setup_id, Unset):
            connection_setup_id = UNSET
        else:
            connection_setup_id = UUID(_connection_setup_id)

        required = d.pop("required", UNSET)

        asynchronous = d.pop("asynchronous", UNSET)

        _operation_id = d.pop("operation_id", UNSET)
        operation_id: UUID | Unset
        if isinstance(_operation_id, Unset):
            operation_id = UNSET
        else:
            operation_id = UUID(_operation_id)

        work_question = cls(
            kind=kind,
            prompt=prompt,
            connection_setup_id=connection_setup_id,
            required=required,
            asynchronous=asynchronous,
            operation_id=operation_id,
        )

        return work_question
