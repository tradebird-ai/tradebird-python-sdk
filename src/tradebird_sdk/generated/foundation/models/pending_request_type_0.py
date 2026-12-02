from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.pending_request_type_0_kind import PendingRequestType0Kind

T = TypeVar("T", bound="PendingRequestType0")


@_attrs_define
class PendingRequestType0:
    """
    Attributes:
        kind (PendingRequestType0Kind):
        id (UUID):
        prompt (str):
    """

    kind: PendingRequestType0Kind
    id: UUID
    prompt: str

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        id = str(self.id)

        prompt = self.prompt

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "id": id,
                "prompt": prompt,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = PendingRequestType0Kind(d.pop("kind"))

        id = UUID(d.pop("id"))

        prompt = d.pop("prompt")

        pending_request_type_0 = cls(
            kind=kind,
            id=id,
            prompt=prompt,
        )

        return pending_request_type_0
