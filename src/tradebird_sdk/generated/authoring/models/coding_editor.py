from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="CodingEditor")


@_attrs_define
class CodingEditor:
    """
    Attributes:
        session_id (UUID):
        generation (int):
        lease_until (datetime.datetime):
    """

    session_id: UUID
    generation: int
    lease_until: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        session_id = str(self.session_id)

        generation = self.generation

        lease_until = self.lease_until.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "session_id": session_id,
                "generation": generation,
                "lease_until": lease_until,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        session_id = UUID(d.pop("session_id"))

        generation = d.pop("generation")

        lease_until = datetime.datetime.fromisoformat(d.pop("lease_until"))

        coding_editor = cls(
            session_id=session_id,
            generation=generation,
            lease_until=lease_until,
        )

        return coding_editor
