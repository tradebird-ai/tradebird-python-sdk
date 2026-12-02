from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ingestion_batch_status import IngestionBatchStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="IngestionBatch")


@_attrs_define
class IngestionBatch:
    """
    Attributes:
        id (UUID):
        total_files (int):
        completed_files (int):
        failed_files (int):
        status (IngestionBatchStatus):
        created_at (datetime.datetime):
        name (None | str | Unset):
        completed_at (datetime.datetime | None | Unset):
    """

    id: UUID
    total_files: int
    completed_files: int
    failed_files: int
    status: IngestionBatchStatus
    created_at: datetime.datetime
    name: None | str | Unset = UNSET
    completed_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        total_files = self.total_files

        completed_files = self.completed_files

        failed_files = self.failed_files

        status = self.status.value

        created_at = self.created_at.isoformat()

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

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
                "total_files": total_files,
                "completed_files": completed_files,
                "failed_files": failed_files,
                "status": status,
                "created_at": created_at,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if completed_at is not UNSET:
            field_dict["completed_at"] = completed_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        total_files = d.pop("total_files")

        completed_files = d.pop("completed_files")

        failed_files = d.pop("failed_files")

        status = IngestionBatchStatus(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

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

        ingestion_batch = cls(
            id=id,
            total_files=total_files,
            completed_files=completed_files,
            failed_files=failed_files,
            status=status,
            created_at=created_at,
            name=name,
            completed_at=completed_at,
        )

        ingestion_batch.additional_properties = d
        return ingestion_batch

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
