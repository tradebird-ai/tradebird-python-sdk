from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.coding_connection_funding import CodingConnectionFunding
from ..models.coding_connection_provider import CodingConnectionProvider
from ..models.coding_connection_state import CodingConnectionState

T = TypeVar("T", bound="CodingConnection")


@_attrs_define
class CodingConnection:
    """
    Attributes:
        id (UUID):
        provider (CodingConnectionProvider):
        state (CodingConnectionState):
        funding (CodingConnectionFunding):
    """

    id: UUID
    provider: CodingConnectionProvider
    state: CodingConnectionState
    funding: CodingConnectionFunding

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        provider = self.provider.value

        state = self.state.value

        funding = self.funding.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "provider": provider,
                "state": state,
                "funding": funding,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        provider = CodingConnectionProvider(d.pop("provider"))

        state = CodingConnectionState(d.pop("state"))

        funding = CodingConnectionFunding(d.pop("funding"))

        coding_connection = cls(
            id=id,
            provider=provider,
            state=state,
            funding=funding,
        )

        return coding_connection
