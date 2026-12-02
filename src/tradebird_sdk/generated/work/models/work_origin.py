from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.work_origin_kind import WorkOriginKind

T = TypeVar("T", bound="WorkOrigin")


@_attrs_define
class WorkOrigin:
    """
    Attributes:
        kind (WorkOriginKind):
        id (UUID):
    """

    kind: WorkOriginKind
    id: UUID

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        id = str(self.id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "id": id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = WorkOriginKind(d.pop("kind"))

        id = UUID(d.pop("id"))

        work_origin = cls(
            kind=kind,
            id=id,
        )

        return work_origin
