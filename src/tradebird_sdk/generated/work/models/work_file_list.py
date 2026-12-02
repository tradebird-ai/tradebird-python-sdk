from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.work_file import WorkFile


T = TypeVar("T", bound="WorkFileList")


@_attrs_define
class WorkFileList:
    """
    Attributes:
        files (list[WorkFile]):
        saved_file_ids (list[UUID]):
    """

    files: list[WorkFile]
    saved_file_ids: list[UUID]

    def to_dict(self) -> dict[str, Any]:
        files = []
        for files_item_data in self.files:
            files_item = files_item_data.to_dict()
            files.append(files_item)

        saved_file_ids = []
        for saved_file_ids_item_data in self.saved_file_ids:
            saved_file_ids_item = str(saved_file_ids_item_data)
            saved_file_ids.append(saved_file_ids_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "files": files,
                "saved_file_ids": saved_file_ids,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.work_file import WorkFile  # noqa: PLC0415

        d = dict(src_dict)
        files = []
        _files = d.pop("files")
        for files_item_data in _files:
            files_item = WorkFile.from_dict(files_item_data)

            files.append(files_item)

        saved_file_ids = []
        _saved_file_ids = d.pop("saved_file_ids")
        for saved_file_ids_item_data in _saved_file_ids:
            saved_file_ids_item = UUID(saved_file_ids_item_data)

            saved_file_ids.append(saved_file_ids_item)

        work_file_list = cls(
            files=files,
            saved_file_ids=saved_file_ids,
        )

        return work_file_list
