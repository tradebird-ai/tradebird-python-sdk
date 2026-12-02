from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="WorkHelpAnswer")


@_attrs_define
class WorkHelpAnswer:
    """
    Attributes:
        answer (str):
        request_key (str):
    """

    answer: str
    request_key: str

    def to_dict(self) -> dict[str, Any]:
        answer = self.answer

        request_key = self.request_key

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "answer": answer,
                "request_key": request_key,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        answer = d.pop("answer")

        request_key = d.pop("request_key")

        work_help_answer = cls(
            answer=answer,
            request_key=request_key,
        )

        return work_help_answer
