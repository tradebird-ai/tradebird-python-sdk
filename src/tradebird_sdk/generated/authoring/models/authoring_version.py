from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="AuthoringVersion")


@_attrs_define
class AuthoringVersion:
    """
    Attributes:
        id (UUID):
        commit_id (str):
        description (str):
        created_at (datetime.datetime):
        created_by (UUID):
    """

    id: UUID
    commit_id: str
    description: str
    created_at: datetime.datetime
    created_by: UUID

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        commit_id = self.commit_id

        description = self.description

        created_at = self.created_at.isoformat()

        created_by = str(self.created_by)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "commit_id": commit_id,
                "description": description,
                "created_at": created_at,
                "created_by": created_by,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        commit_id = d.pop("commit_id")

        description = d.pop("description")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        created_by = UUID(d.pop("created_by"))

        authoring_version = cls(
            id=id,
            commit_id=commit_id,
            description=description,
            created_at=created_at,
            created_by=created_by,
        )

        return authoring_version
