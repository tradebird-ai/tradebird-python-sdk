from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.document_ingestion_status import DocumentIngestionStatus
from ..models.ingestion_source_type import IngestionSourceType
from ..types import UNSET, Unset

T = TypeVar("T", bound="IngestionJob")


@_attrs_define
class IngestionJob:
    """
    Attributes:
        id (UUID):
        source_type (IngestionSourceType):
        filename (str):
        content_type (str):
        size_bytes (int):
        status (DocumentIngestionStatus):
        attempts (int):
        knowledge_items_created (int):
        embeddings_created (int):
        created_at (datetime.datetime):
        document_id (None | Unset | UUID):
        batch_id (None | Unset | UUID):
        blob_url (str | Unset):
        error_message (None | str | Unset):
        started_at (datetime.datetime | None | Unset):
        completed_at (datetime.datetime | None | Unset):
    """

    id: UUID
    source_type: IngestionSourceType
    filename: str
    content_type: str
    size_bytes: int
    status: DocumentIngestionStatus
    attempts: int
    knowledge_items_created: int
    embeddings_created: int
    created_at: datetime.datetime
    document_id: None | Unset | UUID = UNSET
    batch_id: None | Unset | UUID = UNSET
    blob_url: str | Unset = UNSET
    error_message: None | str | Unset = UNSET
    started_at: datetime.datetime | None | Unset = UNSET
    completed_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        source_type = self.source_type.value

        filename = self.filename

        content_type = self.content_type

        size_bytes = self.size_bytes

        status = self.status.value

        attempts = self.attempts

        knowledge_items_created = self.knowledge_items_created

        embeddings_created = self.embeddings_created

        created_at = self.created_at.isoformat()

        document_id: None | str | Unset
        if isinstance(self.document_id, Unset):
            document_id = UNSET
        elif isinstance(self.document_id, UUID):
            document_id = str(self.document_id)
        else:
            document_id = self.document_id

        batch_id: None | str | Unset
        if isinstance(self.batch_id, Unset):
            batch_id = UNSET
        elif isinstance(self.batch_id, UUID):
            batch_id = str(self.batch_id)
        else:
            batch_id = self.batch_id

        blob_url = self.blob_url

        error_message: None | str | Unset
        if isinstance(self.error_message, Unset):
            error_message = UNSET
        else:
            error_message = self.error_message

        started_at: None | str | Unset
        if isinstance(self.started_at, Unset):
            started_at = UNSET
        elif isinstance(self.started_at, datetime.datetime):
            started_at = self.started_at.isoformat()
        else:
            started_at = self.started_at

        completed_at: None | str | Unset
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "source_type": source_type,
                "filename": filename,
                "content_type": content_type,
                "size_bytes": size_bytes,
                "status": status,
                "attempts": attempts,
                "knowledge_items_created": knowledge_items_created,
                "embeddings_created": embeddings_created,
                "created_at": created_at,
            }
        )
        if document_id is not UNSET:
            field_dict["document_id"] = document_id
        if batch_id is not UNSET:
            field_dict["batch_id"] = batch_id
        if blob_url is not UNSET:
            field_dict["blob_url"] = blob_url
        if error_message is not UNSET:
            field_dict["error_message"] = error_message
        if started_at is not UNSET:
            field_dict["started_at"] = started_at
        if completed_at is not UNSET:
            field_dict["completed_at"] = completed_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        source_type = IngestionSourceType(d.pop("source_type"))

        filename = d.pop("filename")

        content_type = d.pop("content_type")

        size_bytes = d.pop("size_bytes")

        status = DocumentIngestionStatus(d.pop("status"))

        attempts = d.pop("attempts")

        knowledge_items_created = d.pop("knowledge_items_created")

        embeddings_created = d.pop("embeddings_created")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_document_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                document_id_type_0 = UUID(data)

                return document_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        document_id = _parse_document_id(d.pop("document_id", UNSET))

        def _parse_batch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                batch_id_type_0 = UUID(data)

                return batch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        batch_id = _parse_batch_id(d.pop("batch_id", UNSET))

        blob_url = d.pop("blob_url", UNSET)

        def _parse_error_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error_message = _parse_error_message(d.pop("error_message", UNSET))

        def _parse_started_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                started_at_type_0 = datetime.datetime.fromisoformat(data)

                return started_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        started_at = _parse_started_at(d.pop("started_at", UNSET))

        def _parse_completed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)

                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        completed_at = _parse_completed_at(d.pop("completed_at", UNSET))

        ingestion_job = cls(
            id=id,
            source_type=source_type,
            filename=filename,
            content_type=content_type,
            size_bytes=size_bytes,
            status=status,
            attempts=attempts,
            knowledge_items_created=knowledge_items_created,
            embeddings_created=embeddings_created,
            created_at=created_at,
            document_id=document_id,
            batch_id=batch_id,
            blob_url=blob_url,
            error_message=error_message,
            started_at=started_at,
            completed_at=completed_at,
        )

        ingestion_job.additional_properties = d
        return ingestion_job

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
