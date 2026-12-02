from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="RestoreAuthoringVersion")


@_attrs_define
class RestoreAuthoringVersion:
    """
    Attributes:
        editor_session_id (UUID):
        editor_generation (int):
        base_snapshot_id (UUID):
    """

    editor_session_id: UUID
    editor_generation: int
    base_snapshot_id: UUID

    def to_dict(self) -> dict[str, Any]:
        editor_session_id = str(self.editor_session_id)

        editor_generation = self.editor_generation

        base_snapshot_id = str(self.base_snapshot_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "editor_session_id": editor_session_id,
                "editor_generation": editor_generation,
                "base_snapshot_id": base_snapshot_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        editor_session_id = UUID(d.pop("editor_session_id"))

        editor_generation = d.pop("editor_generation")

        base_snapshot_id = UUID(d.pop("base_snapshot_id"))

        restore_authoring_version = cls(
            editor_session_id=editor_session_id,
            editor_generation=editor_generation,
            base_snapshot_id=base_snapshot_id,
        )

        return restore_authoring_version
