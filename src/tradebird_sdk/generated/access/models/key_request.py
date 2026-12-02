from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="KeyRequest")


@_attrs_define
class KeyRequest:
    """
    Attributes:
        id (UUID):
        expires_at (datetime.datetime):
        claim_url (str):
    """

    id: UUID
    expires_at: datetime.datetime
    claim_url: str

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        expires_at = self.expires_at.isoformat()

        claim_url = self.claim_url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "expires_at": expires_at,
                "claim_url": claim_url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        claim_url = d.pop("claim_url")

        key_request = cls(
            id=id,
            expires_at=expires_at,
            claim_url=claim_url,
        )

        return key_request
