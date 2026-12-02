from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.pending_request_type_2_kind import PendingRequestType2Kind

T = TypeVar("T", bound="PendingRequestType2")


@_attrs_define
class PendingRequestType2:
    """
    Attributes:
        kind (PendingRequestType2Kind):
        id (UUID):
        setup_id (UUID):
    """

    kind: PendingRequestType2Kind
    id: UUID
    setup_id: UUID

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        id = str(self.id)

        setup_id = str(self.setup_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "id": id,
                "setup_id": setup_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = PendingRequestType2Kind(d.pop("kind"))

        id = UUID(d.pop("id"))

        setup_id = UUID(d.pop("setup_id"))

        pending_request_type_2 = cls(
            kind=kind,
            id=id,
            setup_id=setup_id,
        )

        return pending_request_type_2
