from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.runner_work_report_kind import RunnerWorkReportKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.runner_work_report_result import RunnerWorkReportResult
    from ..models.work_continuation import WorkContinuation
    from ..models.work_observation import WorkObservation
    from ..models.work_question import WorkQuestion


T = TypeVar("T", bound="RunnerWorkReport")


@_attrs_define
class RunnerWorkReport:
    """
    Attributes:
        kind (RunnerWorkReportKind):
        initial_answer (str | Unset): Buyer-safe partial answer accompanying a waiting team question in an external
            sales conversation. Saved privately and sent only through current supplier auto-send and disclosure policy.
            Never include internal notes. Other work/report kinds reject this field.
        saved_file_ids (list[UUID] | Unset): Complete selected-file manifest committed with the continuation; omission
            preserves the previous manifest.
        observation (WorkObservation | Unset):
        result (RunnerWorkReportResult | Unset):
        continuation (WorkContinuation | Unset):
        question (WorkQuestion | Unset):
        message (str | Unset):
        update_sequence (int | Unset):
        answer_sources (list[UUID] | Unset):
    """

    kind: RunnerWorkReportKind
    initial_answer: str | Unset = UNSET
    saved_file_ids: list[UUID] | Unset = UNSET
    observation: WorkObservation | Unset = UNSET
    result: RunnerWorkReportResult | Unset = UNSET
    continuation: WorkContinuation | Unset = UNSET
    question: WorkQuestion | Unset = UNSET
    message: str | Unset = UNSET
    update_sequence: int | Unset = UNSET
    answer_sources: list[UUID] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        initial_answer = self.initial_answer

        saved_file_ids: list[str] | Unset = UNSET
        if not isinstance(self.saved_file_ids, Unset):
            saved_file_ids = []
            for saved_file_ids_item_data in self.saved_file_ids:
                saved_file_ids_item = str(saved_file_ids_item_data)
                saved_file_ids.append(saved_file_ids_item)

        observation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.observation, Unset):
            observation = self.observation.to_dict()

        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()

        continuation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.continuation, Unset):
            continuation = self.continuation.to_dict()

        question: dict[str, Any] | Unset = UNSET
        if not isinstance(self.question, Unset):
            question = self.question.to_dict()

        message = self.message

        update_sequence = self.update_sequence

        answer_sources: list[str] | Unset = UNSET
        if not isinstance(self.answer_sources, Unset):
            answer_sources = []
            for answer_sources_item_data in self.answer_sources:
                answer_sources_item = str(answer_sources_item_data)
                answer_sources.append(answer_sources_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
            }
        )
        if initial_answer is not UNSET:
            field_dict["initial_answer"] = initial_answer
        if saved_file_ids is not UNSET:
            field_dict["saved_file_ids"] = saved_file_ids
        if observation is not UNSET:
            field_dict["observation"] = observation
        if result is not UNSET:
            field_dict["result"] = result
        if continuation is not UNSET:
            field_dict["continuation"] = continuation
        if question is not UNSET:
            field_dict["question"] = question
        if message is not UNSET:
            field_dict["message"] = message
        if update_sequence is not UNSET:
            field_dict["update_sequence"] = update_sequence
        if answer_sources is not UNSET:
            field_dict["answer_sources"] = answer_sources

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.runner_work_report_result import RunnerWorkReportResult  # noqa: PLC0415
        from ..models.work_continuation import WorkContinuation  # noqa: PLC0415
        from ..models.work_observation import WorkObservation  # noqa: PLC0415
        from ..models.work_question import WorkQuestion  # noqa: PLC0415

        d = dict(src_dict)
        kind = RunnerWorkReportKind(d.pop("kind"))

        initial_answer = d.pop("initial_answer", UNSET)

        _saved_file_ids = d.pop("saved_file_ids", UNSET)
        saved_file_ids: list[UUID] | Unset = UNSET
        if _saved_file_ids is not UNSET:
            saved_file_ids = []
            for saved_file_ids_item_data in _saved_file_ids:
                saved_file_ids_item = UUID(saved_file_ids_item_data)

                saved_file_ids.append(saved_file_ids_item)

        _observation = d.pop("observation", UNSET)
        observation: WorkObservation | Unset
        if isinstance(_observation, Unset):
            observation = UNSET
        else:
            observation = WorkObservation.from_dict(_observation)

        _result = d.pop("result", UNSET)
        result: RunnerWorkReportResult | Unset
        if isinstance(_result, Unset):
            result = UNSET
        else:
            result = RunnerWorkReportResult.from_dict(_result)

        _continuation = d.pop("continuation", UNSET)
        continuation: WorkContinuation | Unset
        if isinstance(_continuation, Unset):
            continuation = UNSET
        else:
            continuation = WorkContinuation.from_dict(_continuation)

        _question = d.pop("question", UNSET)
        question: WorkQuestion | Unset
        if isinstance(_question, Unset):
            question = UNSET
        else:
            question = WorkQuestion.from_dict(_question)

        message = d.pop("message", UNSET)

        update_sequence = d.pop("update_sequence", UNSET)

        _answer_sources = d.pop("answer_sources", UNSET)
        answer_sources: list[UUID] | Unset = UNSET
        if _answer_sources is not UNSET:
            answer_sources = []
            for answer_sources_item_data in _answer_sources:
                answer_sources_item = UUID(answer_sources_item_data)

                answer_sources.append(answer_sources_item)

        runner_work_report = cls(
            kind=kind,
            initial_answer=initial_answer,
            saved_file_ids=saved_file_ids,
            observation=observation,
            result=result,
            continuation=continuation,
            question=question,
            message=message,
            update_sequence=update_sequence,
            answer_sources=answer_sources,
        )

        return runner_work_report
