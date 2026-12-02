from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkResponse")


@_attrs_define
class WorkResponse:
    """
    Attributes:
        request_id (UUID):
        answer (str):
        skipped (bool | Unset): Explicitly skip an optional question. Cannot skip required information, connection
            consent or action approval; answer must be empty.
        approved (bool | Unset):
    """

    request_id: UUID
    answer: str
    skipped: bool | Unset = UNSET
    approved: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        request_id = str(self.request_id)

        answer = self.answer

        skipped = self.skipped

        approved = self.approved

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "request_id": request_id,
                "answer": answer,
            }
        )
        if skipped is not UNSET:
            field_dict["skipped"] = skipped
        if approved is not UNSET:
            field_dict["approved"] = approved

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        request_id = UUID(d.pop("request_id"))

        answer = d.pop("answer")

        skipped = d.pop("skipped", UNSET)

        approved = d.pop("approved", UNSET)

        work_response = cls(
            request_id=request_id,
            answer=answer,
            skipped=skipped,
            approved=approved,
        )

        return work_response
