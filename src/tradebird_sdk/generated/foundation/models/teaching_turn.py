from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.teaching_change import TeachingChange
    from ..models.teaching_question import TeachingQuestion


T = TypeVar("T", bound="TeachingTurn")


@_attrs_define
class TeachingTurn:
    """
    Attributes:
        text (str):
        question (TeachingQuestion | Unset):
        change (TeachingChange | Unset):
    """

    text: str
    question: TeachingQuestion | Unset = UNSET
    change: TeachingChange | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        text = self.text

        question: dict[str, Any] | Unset = UNSET
        if not isinstance(self.question, Unset):
            question = self.question.to_dict()

        change: dict[str, Any] | Unset = UNSET
        if not isinstance(self.change, Unset):
            change = self.change.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "text": text,
            }
        )
        if question is not UNSET:
            field_dict["question"] = question
        if change is not UNSET:
            field_dict["change"] = change

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.teaching_change import TeachingChange  # noqa: PLC0415
        from ..models.teaching_question import TeachingQuestion  # noqa: PLC0415

        d = dict(src_dict)
        text = d.pop("text")

        _question = d.pop("question", UNSET)
        question: TeachingQuestion | Unset
        if isinstance(_question, Unset):
            question = UNSET
        else:
            question = TeachingQuestion.from_dict(_question)

        _change = d.pop("change", UNSET)
        change: TeachingChange | Unset
        if isinstance(_change, Unset):
            change = UNSET
        else:
            change = TeachingChange.from_dict(_change)

        teaching_turn = cls(
            text=text,
            question=question,
            change=change,
        )

        return teaching_turn
