from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="AuthoringProject")


@_attrs_define
class AuthoringProject:
    """
    Attributes:
        id (UUID):
        name (str):
        created_at (datetime.datetime):
        editor_generation (int):
        can_write (bool):
        can_manage (bool):
        snapshot_id (UUID | Unset):
        editor_session_id (UUID | Unset):
    """

    id: UUID
    name: str
    created_at: datetime.datetime
    editor_generation: int
    can_write: bool
    can_manage: bool
    snapshot_id: UUID | Unset = UNSET
    editor_session_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        created_at = self.created_at.isoformat()

        editor_generation = self.editor_generation

        can_write = self.can_write

        can_manage = self.can_manage

        snapshot_id: str | Unset = UNSET
        if not isinstance(self.snapshot_id, Unset):
            snapshot_id = str(self.snapshot_id)

        editor_session_id: str | Unset = UNSET
        if not isinstance(self.editor_session_id, Unset):
            editor_session_id = str(self.editor_session_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "created_at": created_at,
                "editor_generation": editor_generation,
                "can_write": can_write,
                "can_manage": can_manage,
            }
        )
        if snapshot_id is not UNSET:
            field_dict["snapshot_id"] = snapshot_id
        if editor_session_id is not UNSET:
            field_dict["editor_session_id"] = editor_session_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        name = d.pop("name")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        editor_generation = d.pop("editor_generation")

        can_write = d.pop("can_write")

        can_manage = d.pop("can_manage")

        _snapshot_id = d.pop("snapshot_id", UNSET)
        snapshot_id: UUID | Unset
        if isinstance(_snapshot_id, Unset):
            snapshot_id = UNSET
        else:
            snapshot_id = UUID(_snapshot_id)

        _editor_session_id = d.pop("editor_session_id", UNSET)
        editor_session_id: UUID | Unset
        if isinstance(_editor_session_id, Unset):
            editor_session_id = UNSET
        else:
            editor_session_id = UUID(_editor_session_id)

        authoring_project = cls(
            id=id,
            name=name,
            created_at=created_at,
            editor_generation=editor_generation,
            can_write=can_write,
            can_manage=can_manage,
            snapshot_id=snapshot_id,
            editor_session_id=editor_session_id,
        )

        return authoring_project
