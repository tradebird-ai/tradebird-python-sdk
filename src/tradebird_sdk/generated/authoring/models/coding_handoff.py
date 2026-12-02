from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="CodingHandoff")


@_attrs_define
class CodingHandoff:
    """
    Attributes:
        attempt_id (UUID):
        expires_at (datetime.datetime):
        url (str):
    """

    attempt_id: UUID
    expires_at: datetime.datetime
    url: str

    def to_dict(self) -> dict[str, Any]:
        attempt_id = str(self.attempt_id)

        expires_at = self.expires_at.isoformat()

        url = self.url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "attempt_id": attempt_id,
                "expires_at": expires_at,
                "url": url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        attempt_id = UUID(d.pop("attempt_id"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        url = d.pop("url")

        coding_handoff = cls(
            attempt_id=attempt_id,
            expires_at=expires_at,
            url=url,
        )

        return coding_handoff
