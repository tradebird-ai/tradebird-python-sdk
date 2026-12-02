from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.ingestion_batch_status import IngestionBatchStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkspaceIngestionBatchQuery")


@_attrs_define
class WorkspaceIngestionBatchQuery:
    """
    Attributes:
        limit (int | Unset):  Default: 50.
        before (UUID | Unset):
        status (IngestionBatchStatus | Unset):
    """

    limit: int | Unset = 50
    before: UUID | Unset = UNSET
    status: IngestionBatchStatus | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        limit = self.limit

        before: str | Unset = UNSET
        if not isinstance(self.before, Unset):
            before = str(self.before)

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if limit is not UNSET:
            field_dict["limit"] = limit
        if before is not UNSET:
            field_dict["before"] = before
        if status is not UNSET:
            field_dict["status"] = status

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

        _status = d.pop("status", UNSET)
        status: IngestionBatchStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = IngestionBatchStatus(_status)

        workspace_ingestion_batch_query = cls(
            limit=limit,
            before=before,
            status=status,
        )

        return workspace_ingestion_batch_query
