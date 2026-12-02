from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="OperationReference")


@_attrs_define
class OperationReference:
    """Reference only; preparation and execution authority arrive with A3.

    Attributes:
        work_id (UUID):
        operation_id (UUID):
    """

    work_id: UUID
    operation_id: UUID

    def to_dict(self) -> dict[str, Any]:
        work_id = str(self.work_id)

        operation_id = str(self.operation_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "work_id": work_id,
                "operation_id": operation_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        work_id = UUID(d.pop("work_id"))

        operation_id = UUID(d.pop("operation_id"))

        operation_reference = cls(
            work_id=work_id,
            operation_id=operation_id,
        )

        return operation_reference
