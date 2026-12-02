from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.authoring_file import AuthoringFile


T = TypeVar("T", bound="SaveAuthoringSource")


@_attrs_define
class SaveAuthoringSource:
    """
    Attributes:
        editor_session_id (UUID):
        editor_generation (int):
        description (str):
        files (list[AuthoringFile]):
        remove (list[str]):
        base_snapshot_id (UUID | Unset):
    """

    editor_session_id: UUID
    editor_generation: int
    description: str
    files: list[AuthoringFile]
    remove: list[str]
    base_snapshot_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        editor_session_id = str(self.editor_session_id)

        editor_generation = self.editor_generation

        description = self.description

        files = []
        for files_item_data in self.files:
            files_item = files_item_data.to_dict()
            files.append(files_item)

        remove = self.remove

        base_snapshot_id: str | Unset = UNSET
        if not isinstance(self.base_snapshot_id, Unset):
            base_snapshot_id = str(self.base_snapshot_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "editor_session_id": editor_session_id,
                "editor_generation": editor_generation,
                "description": description,
                "files": files,
                "remove": remove,
            }
        )
        if base_snapshot_id is not UNSET:
            field_dict["base_snapshot_id"] = base_snapshot_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.authoring_file import AuthoringFile  # noqa: PLC0415

        d = dict(src_dict)
        editor_session_id = UUID(d.pop("editor_session_id"))

        editor_generation = d.pop("editor_generation")

        description = d.pop("description")

        files = []
        _files = d.pop("files")
        for files_item_data in _files:
            files_item = AuthoringFile.from_dict(files_item_data)

            files.append(files_item)

        remove = cast(list[str], d.pop("remove"))

        _base_snapshot_id = d.pop("base_snapshot_id", UNSET)
        base_snapshot_id: UUID | Unset
        if isinstance(_base_snapshot_id, Unset):
            base_snapshot_id = UNSET
        else:
            base_snapshot_id = UUID(_base_snapshot_id)

        save_authoring_source = cls(
            editor_session_id=editor_session_id,
            editor_generation=editor_generation,
            description=description,
            files=files,
            remove=remove,
            base_snapshot_id=base_snapshot_id,
        )

        return save_authoring_source
