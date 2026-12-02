from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.bulk_upload_job_info import BulkUploadJobInfo
    from ..models.skipped_file_info import SkippedFileInfo


T = TypeVar("T", bound="DocumentBulkUploadResponse")


@_attrs_define
class DocumentBulkUploadResponse:
    """
    Attributes:
        batch_id (UUID):
        total_files (int):
        skipped_files (list[SkippedFileInfo]):
        jobs (list[BulkUploadJobInfo]):
        batch_name (None | str | Unset):
    """

    batch_id: UUID
    total_files: int
    skipped_files: list[SkippedFileInfo]
    jobs: list[BulkUploadJobInfo]
    batch_name: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        batch_id = str(self.batch_id)

        total_files = self.total_files

        skipped_files = []
        for skipped_files_item_data in self.skipped_files:
            skipped_files_item = skipped_files_item_data.to_dict()
            skipped_files.append(skipped_files_item)

        jobs = []
        for jobs_item_data in self.jobs:
            jobs_item = jobs_item_data.to_dict()
            jobs.append(jobs_item)

        batch_name: None | str | Unset
        if isinstance(self.batch_name, Unset):
            batch_name = UNSET
        else:
            batch_name = self.batch_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "batch_id": batch_id,
                "total_files": total_files,
                "skipped_files": skipped_files,
                "jobs": jobs,
            }
        )
        if batch_name is not UNSET:
            field_dict["batch_name"] = batch_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.bulk_upload_job_info import BulkUploadJobInfo  # noqa: PLC0415
        from ..models.skipped_file_info import SkippedFileInfo  # noqa: PLC0415

        d = dict(src_dict)
        batch_id = UUID(d.pop("batch_id"))

        total_files = d.pop("total_files")

        skipped_files = []
        _skipped_files = d.pop("skipped_files")
        for skipped_files_item_data in _skipped_files:
            skipped_files_item = SkippedFileInfo.from_dict(skipped_files_item_data)

            skipped_files.append(skipped_files_item)

        jobs = []
        _jobs = d.pop("jobs")
        for jobs_item_data in _jobs:
            jobs_item = BulkUploadJobInfo.from_dict(jobs_item_data)

            jobs.append(jobs_item)

        def _parse_batch_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        batch_name = _parse_batch_name(d.pop("batch_name", UNSET))

        document_bulk_upload_response = cls(
            batch_id=batch_id,
            total_files=total_files,
            skipped_files=skipped_files,
            jobs=jobs,
            batch_name=batch_name,
        )

        document_bulk_upload_response.additional_properties = d
        return document_bulk_upload_response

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
