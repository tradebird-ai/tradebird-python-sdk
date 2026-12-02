from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.agent_policy_invocation import AgentPolicyInvocation

T = TypeVar("T", bound="AgentPolicy")


@_attrs_define
class AgentPolicy:
    """
    Attributes:
        invocation (AgentPolicyInvocation):
        user_ids (list[UUID]):
        agent_ids (list[UUID]):
        allow_delegation (bool):
        max_delegation_depth (int):
    """

    invocation: AgentPolicyInvocation
    user_ids: list[UUID]
    agent_ids: list[UUID]
    allow_delegation: bool
    max_delegation_depth: int

    def to_dict(self) -> dict[str, Any]:
        invocation = self.invocation.value

        user_ids = []
        for user_ids_item_data in self.user_ids:
            user_ids_item = str(user_ids_item_data)
            user_ids.append(user_ids_item)

        agent_ids = []
        for agent_ids_item_data in self.agent_ids:
            agent_ids_item = str(agent_ids_item_data)
            agent_ids.append(agent_ids_item)

        allow_delegation = self.allow_delegation

        max_delegation_depth = self.max_delegation_depth

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "invocation": invocation,
                "user_ids": user_ids,
                "agent_ids": agent_ids,
                "allow_delegation": allow_delegation,
                "max_delegation_depth": max_delegation_depth,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        invocation = AgentPolicyInvocation(d.pop("invocation"))

        user_ids = []
        _user_ids = d.pop("user_ids")
        for user_ids_item_data in _user_ids:
            user_ids_item = UUID(user_ids_item_data)

            user_ids.append(user_ids_item)

        agent_ids = []
        _agent_ids = d.pop("agent_ids")
        for agent_ids_item_data in _agent_ids:
            agent_ids_item = UUID(agent_ids_item_data)

            agent_ids.append(agent_ids_item)

        allow_delegation = d.pop("allow_delegation")

        max_delegation_depth = d.pop("max_delegation_depth")

        agent_policy = cls(
            invocation=invocation,
            user_ids=user_ids,
            agent_ids=agent_ids,
            allow_delegation=allow_delegation,
            max_delegation_depth=max_delegation_depth,
        )

        return agent_policy
