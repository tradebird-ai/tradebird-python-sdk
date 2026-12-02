from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.agent_model_funding import AgentModelFunding
from ..types import UNSET, Unset

T = TypeVar("T", bound="AgentModel")


@_attrs_define
class AgentModel:
    """
    Attributes:
        provider (str):
        name (str):
        funding (AgentModelFunding | Unset): Omitted preserves direct-provider credentials for existing projects.
            Company uses the managed allowance.
        connection_id (UUID | Unset): Approved model-provider connection for managed customer-key funding.
    """

    provider: str
    name: str
    funding: AgentModelFunding | Unset = UNSET
    connection_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        name = self.name

        funding: str | Unset = UNSET
        if not isinstance(self.funding, Unset):
            funding = self.funding.value

        connection_id: str | Unset = UNSET
        if not isinstance(self.connection_id, Unset):
            connection_id = str(self.connection_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "provider": provider,
                "name": name,
            }
        )
        if funding is not UNSET:
            field_dict["funding"] = funding
        if connection_id is not UNSET:
            field_dict["connection_id"] = connection_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        provider = d.pop("provider")

        name = d.pop("name")

        _funding = d.pop("funding", UNSET)
        funding: AgentModelFunding | Unset
        if isinstance(_funding, Unset):
            funding = UNSET
        else:
            funding = AgentModelFunding(_funding)

        _connection_id = d.pop("connection_id", UNSET)
        connection_id: UUID | Unset
        if isinstance(_connection_id, Unset):
            connection_id = UNSET
        else:
            connection_id = UUID(_connection_id)

        agent_model = cls(
            provider=provider,
            name=name,
            funding=funding,
            connection_id=connection_id,
        )

        return agent_model
