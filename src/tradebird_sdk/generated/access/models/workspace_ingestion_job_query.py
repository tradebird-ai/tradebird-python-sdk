from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.document_ingestion_status import DocumentIngestionStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkspaceIngestionJobQuery")


@_attrs_define
class WorkspaceIngestionJobQuery:
    """
    Attributes:
        limit (int | Unset):  Default: 50.
        before (UUID | Unset):
        batch_id (UUID | Unset):
        status (DocumentIngestionStatus | Unset):
        created_after (datetime.datetime | Unset):
        created_before (datetime.datetime | Unset):
    """

    limit: int | Unset = 50
    before: UUID | Unset = UNSET
    batch_id: UUID | Unset = UNSET
    status: DocumentIngestionStatus | Unset = UNSET
    created_after: datetime.datetime | Unset = UNSET
    created_before: datetime.datetime | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        limit = self.limit

        before: str | Unset = UNSET
        if not isinstance(self.before, Unset):
            before = str(self.before)

        batch_id: str | Unset = UNSET
        if not isinstance(self.batch_id, Unset):
            batch_id = str(self.batch_id)

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        created_after: str | Unset = UNSET
        if not isinstance(self.created_after, Unset):
            created_after = self.created_after.isoformat()

        created_before: str | Unset = UNSET
        if not isinstance(self.created_before, Unset):
            created_before = self.created_before.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if limit is not UNSET:
            field_dict["limit"] = limit
        if before is not UNSET:
            field_dict["before"] = before
        if batch_id is not UNSET:
            field_dict["batch_id"] = batch_id
        if status is not UNSET:
            field_dict["status"] = status
        if created_after is not UNSET:
            field_dict["created_after"] = created_after
        if created_before is not UNSET:
            field_dict["created_before"] = created_before

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        limit = d.pop("limit", UNSET)

        _before = d.pop("before", UNSET)
        before: UUID | Unset
        if isinstance(_before, Unset):
            before = UNSET
        else:
            before = UUID(_before)

        _batch_id = d.pop("batch_id", UNSET)
        batch_id: UUID | Unset
        if isinstance(_batch_id, Unset):
            batch_id = UNSET
        else:
            batch_id = UUID(_batch_id)

        _status = d.pop("status", UNSET)
        status: DocumentIngestionStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = DocumentIngestionStatus(_status)

        _created_after = d.pop("created_after", UNSET)
        created_after: datetime.datetime | Unset
        if isinstance(_created_after, Unset):
            created_after = UNSET
        else:
            created_after = datetime.datetime.fromisoformat(_created_after)

        _created_before = d.pop("created_before", UNSET)
        created_before: datetime.datetime | Unset
        if isinstance(_created_before, Unset):
            created_before = UNSET
        else:
            created_before = datetime.datetime.fromisoformat(_created_before)

        workspace_ingestion_job_query = cls(
            limit=limit,
            before=before,
            batch_id=batch_id,
            status=status,
            created_after=created_after,
            created_before=created_before,
        )

        return workspace_ingestion_job_query
