from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.document_ingestion_status import DocumentIngestionStatus
from ..models.document_type import DocumentType
from ..types import UNSET, Unset

T = TypeVar("T", bound="DocumentQuery")


@_attrs_define
class DocumentQuery:
    """
    Attributes:
        limit (int | Unset):  Default: 50.
        cursor (UUID | Unset):
        query (str | Unset):
        buying_space_id (UUID | Unset):
        conversation_id (UUID | Unset):
        document_type (DocumentType | Unset):
        ingestion_status (DocumentIngestionStatus | Unset):
    """

    limit: int | Unset = 50
    cursor: UUID | Unset = UNSET
    query: str | Unset = UNSET
    buying_space_id: UUID | Unset = UNSET
    conversation_id: UUID | Unset = UNSET
    document_type: DocumentType | Unset = UNSET
    ingestion_status: DocumentIngestionStatus | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        limit = self.limit

        cursor: str | Unset = UNSET
        if not isinstance(self.cursor, Unset):
            cursor = str(self.cursor)

        query = self.query

        buying_space_id: str | Unset = UNSET
        if not isinstance(self.buying_space_id, Unset):
            buying_space_id = str(self.buying_space_id)

        conversation_id: str | Unset = UNSET
        if not isinstance(self.conversation_id, Unset):
            conversation_id = str(self.conversation_id)

        document_type: str | Unset = UNSET
        if not isinstance(self.document_type, Unset):
            document_type = self.document_type.value

        ingestion_status: str | Unset = UNSET
        if not isinstance(self.ingestion_status, Unset):
            ingestion_status = self.ingestion_status.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if limit is not UNSET:
            field_dict["limit"] = limit
        if cursor is not UNSET:
            field_dict["cursor"] = cursor
        if query is not UNSET:
            field_dict["query"] = query
        if buying_space_id is not UNSET:
            field_dict["buying_space_id"] = buying_space_id
        if conversation_id is not UNSET:
            field_dict["conversation_id"] = conversation_id
        if document_type is not UNSET:
            field_dict["document_type"] = document_type
        if ingestion_status is not UNSET:
            field_dict["ingestion_status"] = ingestion_status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        limit = d.pop("limit", UNSET)

        _cursor = d.pop("cursor", UNSET)
        cursor: UUID | Unset
        if isinstance(_cursor, Unset):
            cursor = UNSET
        else:
            cursor = UUID(_cursor)

        query = d.pop("query", UNSET)

        _buying_space_id = d.pop("buying_space_id", UNSET)
        buying_space_id: UUID | Unset
        if isinstance(_buying_space_id, Unset):
            buying_space_id = UNSET
        else:
            buying_space_id = UUID(_buying_space_id)

        _conversation_id = d.pop("conversation_id", UNSET)
        conversation_id: UUID | Unset
        if isinstance(_conversation_id, Unset):
            conversation_id = UNSET
        else:
            conversation_id = UUID(_conversation_id)

        _document_type = d.pop("document_type", UNSET)
        document_type: DocumentType | Unset
        if isinstance(_document_type, Unset):
            document_type = UNSET
        else:
            document_type = DocumentType(_document_type)

        _ingestion_status = d.pop("ingestion_status", UNSET)
        ingestion_status: DocumentIngestionStatus | Unset
        if isinstance(_ingestion_status, Unset):
            ingestion_status = UNSET
        else:
            ingestion_status = DocumentIngestionStatus(_ingestion_status)

        document_query = cls(
            limit=limit,
            cursor=cursor,
            query=query,
            buying_space_id=buying_space_id,
            conversation_id=conversation_id,
            document_type=document_type,
            ingestion_status=ingestion_status,
        )

        return document_query
