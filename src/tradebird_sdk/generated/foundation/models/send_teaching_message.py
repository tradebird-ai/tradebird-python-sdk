from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.regional_context import RegionalContext


T = TypeVar("T", bound="SendTeachingMessage")


@_attrs_define
class SendTeachingMessage:
    """
    Attributes:
        text (str):
        regional_context (RegionalContext | Unset): Optional client regional hints, never identity, exact location or
            authority. Only used for the requesting person's root conversation.
        document_ids (list[UUID] | Unset):
        question_id (str | Unset):
        skipped (bool | Unset):
    """

    text: str
    regional_context: RegionalContext | Unset = UNSET
    document_ids: list[UUID] | Unset = UNSET
    question_id: str | Unset = UNSET
    skipped: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        text = self.text

        regional_context: dict[str, Any] | Unset = UNSET
        if not isinstance(self.regional_context, Unset):
            regional_context = self.regional_context.to_dict()

        document_ids: list[str] | Unset = UNSET
        if not isinstance(self.document_ids, Unset):
            document_ids = []
            for document_ids_item_data in self.document_ids:
                document_ids_item = str(document_ids_item_data)
                document_ids.append(document_ids_item)

        question_id = self.question_id

        skipped = self.skipped

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "text": text,
            }
        )
        if regional_context is not UNSET:
            field_dict["regional_context"] = regional_context
        if document_ids is not UNSET:
            field_dict["document_ids"] = document_ids
        if question_id is not UNSET:
            field_dict["question_id"] = question_id
        if skipped is not UNSET:
            field_dict["skipped"] = skipped

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.regional_context import RegionalContext  # noqa: PLC0415

        d = dict(src_dict)
        text = d.pop("text")

        _regional_context = d.pop("regional_context", UNSET)
        regional_context: RegionalContext | Unset
        if isinstance(_regional_context, Unset):
            regional_context = UNSET
        else:
            regional_context = RegionalContext.from_dict(_regional_context)

        _document_ids = d.pop("document_ids", UNSET)
        document_ids: list[UUID] | Unset = UNSET
        if _document_ids is not UNSET:
            document_ids = []
            for document_ids_item_data in _document_ids:
                document_ids_item = UUID(document_ids_item_data)

                document_ids.append(document_ids_item)

        question_id = d.pop("question_id", UNSET)

        skipped = d.pop("skipped", UNSET)

        send_teaching_message = cls(
            text=text,
            regional_context=regional_context,
            document_ids=document_ids,
            question_id=question_id,
            skipped=skipped,
        )

        return send_teaching_message
