from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.coding_question_answer_status import CodingQuestionAnswerStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="CodingQuestionAnswer")


@_attrs_define
class CodingQuestionAnswer:
    """
    Attributes:
        question_id (str):
        status (CodingQuestionAnswerStatus):
        answer (str | Unset):
        question (str | Unset):
    """

    question_id: str
    status: CodingQuestionAnswerStatus
    answer: str | Unset = UNSET
    question: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        question_id = self.question_id

        status = self.status.value

        answer = self.answer

        question = self.question

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "question_id": question_id,
                "status": status,
            }
        )
        if answer is not UNSET:
            field_dict["answer"] = answer
        if question is not UNSET:
            field_dict["question"] = question

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        question_id = d.pop("question_id")

        status = CodingQuestionAnswerStatus(d.pop("status"))

        answer = d.pop("answer", UNSET)

        question = d.pop("question", UNSET)

        coding_question_answer = cls(
            question_id=question_id,
            status=status,
            answer=answer,
            question=question,
        )

        return coding_question_answer
