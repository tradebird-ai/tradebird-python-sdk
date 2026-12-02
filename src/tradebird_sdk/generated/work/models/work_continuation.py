from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.work_continuation_payload import WorkContinuationPayload


T = TypeVar("T", bound="WorkContinuation")


@_attrs_define
class WorkContinuation:
    """
    Attributes:
        format_ (str):
        version (int):
        payload (WorkContinuationPayload):
    """

    format_: str
    version: int
    payload: WorkContinuationPayload

    def to_dict(self) -> dict[str, Any]:
        format_ = self.format_

        version = self.version

        payload = self.payload.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "format": format_,
                "version": version,
                "payload": payload,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.work_continuation_payload import WorkContinuationPayload  # noqa: PLC0415

        d = dict(src_dict)
        format_ = d.pop("format")

        version = d.pop("version")

        payload = WorkContinuationPayload.from_dict(d.pop("payload"))

        work_continuation = cls(
            format_=format_,
            version=version,
            payload=payload,
        )

        return work_continuation
