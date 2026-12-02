from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.pending_request_type_1_kind import PendingRequestType1Kind

T = TypeVar("T", bound="PendingRequestType1")


@_attrs_define
class PendingRequestType1:
    """
    Attributes:
        kind (PendingRequestType1Kind):
        id (UUID):
        operation_id (UUID):
    """

    kind: PendingRequestType1Kind
    id: UUID
    operation_id: UUID

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        id = str(self.id)

        operation_id = str(self.operation_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "id": id,
                "operation_id": operation_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = PendingRequestType1Kind(d.pop("kind"))

        id = UUID(d.pop("id"))

        operation_id = UUID(d.pop("operation_id"))

        pending_request_type_1 = cls(
            kind=kind,
            id=id,
            operation_id=operation_id,
        )

        return pending_request_type_1
