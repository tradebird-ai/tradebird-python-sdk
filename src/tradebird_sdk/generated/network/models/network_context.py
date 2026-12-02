from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="NetworkContext")


@_attrs_define
class NetworkContext:
    """
    Attributes:
        id (UUID):
        context_token (str): Secret anonymous continuation; never identity, workspace authority or a public link.
        expires_at (datetime.datetime):
    """

    id: UUID
    context_token: str
    expires_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        context_token = self.context_token

        expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "context_token": context_token,
                "expires_at": expires_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        context_token = d.pop("context_token")

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        network_context = cls(
            id=id,
            context_token=context_token,
            expires_at=expires_at,
        )

        return network_context
