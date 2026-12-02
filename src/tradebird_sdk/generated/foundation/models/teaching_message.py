from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.teaching_message_role import TeachingMessageRole
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.teaching_proposal import TeachingProposal
    from ..models.teaching_question import TeachingQuestion


T = TypeVar("T", bound="TeachingMessage")


@_attrs_define
class TeachingMessage:
    """
    Attributes:
        id (UUID):
        role (TeachingMessageRole):
        text (str):
        created_at (datetime.datetime):
        document_ids (list[UUID] | Unset):
        question (TeachingQuestion | Unset):
        proposal (TeachingProposal | Unset):
    """

    id: UUID
    role: TeachingMessageRole
    text: str
    created_at: datetime.datetime
    document_ids: list[UUID] | Unset = UNSET
    question: TeachingQuestion | Unset = UNSET
    proposal: TeachingProposal | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        role = self.role.value

        text = self.text

        created_at = self.created_at.isoformat()

        document_ids: list[str] | Unset = UNSET
        if not isinstance(self.document_ids, Unset):
            document_ids = []
            for document_ids_item_data in self.document_ids:
                document_ids_item = str(document_ids_item_data)
                document_ids.append(document_ids_item)

        question: dict[str, Any] | Unset = UNSET
        if not isinstance(self.question, Unset):
            question = self.question.to_dict()

        proposal: dict[str, Any] | Unset = UNSET
        if not isinstance(self.proposal, Unset):
            proposal = self.proposal.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "role": role,
                "text": text,
                "created_at": created_at,
            }
        )
        if document_ids is not UNSET:
            field_dict["document_ids"] = document_ids
        if question is not UNSET:
            field_dict["question"] = question
        if proposal is not UNSET:
            field_dict["proposal"] = proposal

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.teaching_proposal import TeachingProposal  # noqa: PLC0415
        from ..models.teaching_question import TeachingQuestion  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        role = TeachingMessageRole(d.pop("role"))

        text = d.pop("text")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        _document_ids = d.pop("document_ids", UNSET)
        document_ids: list[UUID] | Unset = UNSET
        if _document_ids is not UNSET:
            document_ids = []
            for document_ids_item_data in _document_ids:
                document_ids_item = UUID(document_ids_item_data)

                document_ids.append(document_ids_item)

        _question = d.pop("question", UNSET)
        question: TeachingQuestion | Unset
        if isinstance(_question, Unset):
            question = UNSET
        else:
            question = TeachingQuestion.from_dict(_question)

        _proposal = d.pop("proposal", UNSET)
        proposal: TeachingProposal | Unset
        if isinstance(_proposal, Unset):
            proposal = UNSET
        else:
            proposal = TeachingProposal.from_dict(_proposal)

        teaching_message = cls(
            id=id,
            role=role,
            text=text,
            created_at=created_at,
            document_ids=document_ids,
            question=question,
            proposal=proposal,
        )

        return teaching_message
