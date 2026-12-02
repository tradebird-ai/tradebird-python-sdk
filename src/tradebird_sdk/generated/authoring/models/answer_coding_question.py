from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.coding_attachment import CodingAttachment
    from ..models.coding_question_answer import CodingQuestionAnswer
    from ..models.coding_reference import CodingReference


T = TypeVar("T", bound="AnswerCodingQuestion")


@_attrs_define
class AnswerCodingQuestion:
    """
    Attributes:
        question_id (str):
        answer (str):
        approve_plan (bool | Unset): Explicit approval of the latest proposed plan. Requires a single plan question and
            expected_snapshot_id; never authorizes publication.
        expected_snapshot_id (UUID | Unset): Required for approving a plan. The project must still have this source
            snapshot.
        answers (list[CodingQuestionAnswer] | Unset): Complete question group submitted atomically. Unanswered entries
            remain explicit when the user replies conversationally.
        attachments (list[CodingAttachment] | Unset):
        references (list[CodingReference] | Unset):
    """

    question_id: str
    answer: str
    approve_plan: bool | Unset = UNSET
    expected_snapshot_id: UUID | Unset = UNSET
    answers: list[CodingQuestionAnswer] | Unset = UNSET
    attachments: list[CodingAttachment] | Unset = UNSET
    references: list[CodingReference] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        question_id = self.question_id

        answer = self.answer

        approve_plan = self.approve_plan

        expected_snapshot_id: str | Unset = UNSET
        if not isinstance(self.expected_snapshot_id, Unset):
            expected_snapshot_id = str(self.expected_snapshot_id)

        answers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.answers, Unset):
            answers = []
            for answers_item_data in self.answers:
                answers_item = answers_item_data.to_dict()
                answers.append(answers_item)

        attachments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.attachments, Unset):
            attachments = []
            for attachments_item_data in self.attachments:
                attachments_item = attachments_item_data.to_dict()
                attachments.append(attachments_item)

        references: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.references, Unset):
            references = []
            for references_item_data in self.references:
                references_item = references_item_data.to_dict()
                references.append(references_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "question_id": question_id,
                "answer": answer,
            }
        )
        if approve_plan is not UNSET:
            field_dict["approve_plan"] = approve_plan
        if expected_snapshot_id is not UNSET:
            field_dict["expected_snapshot_id"] = expected_snapshot_id
        if answers is not UNSET:
            field_dict["answers"] = answers
        if attachments is not UNSET:
            field_dict["attachments"] = attachments
        if references is not UNSET:
            field_dict["references"] = references

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.coding_attachment import CodingAttachment  # noqa: PLC0415
        from ..models.coding_question_answer import CodingQuestionAnswer  # noqa: PLC0415
        from ..models.coding_reference import CodingReference  # noqa: PLC0415

        d = dict(src_dict)
        question_id = d.pop("question_id")

        answer = d.pop("answer")

        approve_plan = d.pop("approve_plan", UNSET)

        _expected_snapshot_id = d.pop("expected_snapshot_id", UNSET)
        expected_snapshot_id: UUID | Unset
        if isinstance(_expected_snapshot_id, Unset):
            expected_snapshot_id = UNSET
        else:
            expected_snapshot_id = UUID(_expected_snapshot_id)

        _answers = d.pop("answers", UNSET)
        answers: list[CodingQuestionAnswer] | Unset = UNSET
        if _answers is not UNSET:
            answers = []
            for answers_item_data in _answers:
                answers_item = CodingQuestionAnswer.from_dict(answers_item_data)

                answers.append(answers_item)

        _attachments = d.pop("attachments", UNSET)
        attachments: list[CodingAttachment] | Unset = UNSET
        if _attachments is not UNSET:
            attachments = []
            for attachments_item_data in _attachments:
                attachments_item = CodingAttachment.from_dict(attachments_item_data)

                attachments.append(attachments_item)

        _references = d.pop("references", UNSET)
        references: list[CodingReference] | Unset = UNSET
        if _references is not UNSET:
            references = []
            for references_item_data in _references:
                references_item = CodingReference.from_dict(references_item_data)

                references.append(references_item)

        answer_coding_question = cls(
            question_id=question_id,
            answer=answer,
            approve_plan=approve_plan,
            expected_snapshot_id=expected_snapshot_id,
            answers=answers,
            attachments=attachments,
            references=references,
        )

        return answer_coding_question
