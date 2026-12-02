from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.start_agent_project_operation_arguments import StartAgentProjectOperationArguments


T = TypeVar("T", bound="StartAgentProjectOperation")


@_attrs_define
class StartAgentProjectOperation:
    """
    Attributes:
        snapshot_id (UUID):
        agent_ids (list[UUID]):
        confirm (bool):
        deliver_handovers (bool | Unset): Explicitly send a completed synthetic buyer test's structured handover to the
            current configured team destinations. Requires integration-management authority. Omit for routine QA. Does not
            publish. Default: False.
        entrypoint (str | Unset): One reviewed agent to test in the current workspace. Managed tests use attempt-scoped
            gateways, without raw live connector credentials. Tests never publish the revision.
        arguments (StartAgentProjectOperationArguments | Unset):
        operation_key (str | Unset):
        build_id (UUID | Unset): Completed build to review. No agent is changed by a review.
        review_id (UUID | Unset): Exact review to publish when confirm is true.
        agent_keys (list[str] | Unset): Entrypoints to include. Omit or leave empty to include every agent.
    """

    snapshot_id: UUID
    agent_ids: list[UUID]
    confirm: bool
    deliver_handovers: bool | Unset = False
    entrypoint: str | Unset = UNSET
    arguments: StartAgentProjectOperationArguments | Unset = UNSET
    operation_key: str | Unset = UNSET
    build_id: UUID | Unset = UNSET
    review_id: UUID | Unset = UNSET
    agent_keys: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        snapshot_id = str(self.snapshot_id)

        agent_ids = []
        for agent_ids_item_data in self.agent_ids:
            agent_ids_item = str(agent_ids_item_data)
            agent_ids.append(agent_ids_item)

        confirm = self.confirm

        deliver_handovers = self.deliver_handovers

        entrypoint = self.entrypoint

        arguments: dict[str, Any] | Unset = UNSET
        if not isinstance(self.arguments, Unset):
            arguments = self.arguments.to_dict()

        operation_key = self.operation_key

        build_id: str | Unset = UNSET
        if not isinstance(self.build_id, Unset):
            build_id = str(self.build_id)

        review_id: str | Unset = UNSET
        if not isinstance(self.review_id, Unset):
            review_id = str(self.review_id)

        agent_keys: list[str] | Unset = UNSET
        if not isinstance(self.agent_keys, Unset):
            agent_keys = self.agent_keys

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "snapshot_id": snapshot_id,
                "agent_ids": agent_ids,
                "confirm": confirm,
            }
        )
        if deliver_handovers is not UNSET:
            field_dict["deliver_handovers"] = deliver_handovers
        if entrypoint is not UNSET:
            field_dict["entrypoint"] = entrypoint
        if arguments is not UNSET:
            field_dict["arguments"] = arguments
        if operation_key is not UNSET:
            field_dict["operation_key"] = operation_key
        if build_id is not UNSET:
            field_dict["build_id"] = build_id
        if review_id is not UNSET:
            field_dict["review_id"] = review_id
        if agent_keys is not UNSET:
            field_dict["agent_keys"] = agent_keys

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.start_agent_project_operation_arguments import (
            StartAgentProjectOperationArguments,  # noqa: PLC0415
        )

        d = dict(src_dict)
        snapshot_id = UUID(d.pop("snapshot_id"))

        agent_ids = []
        _agent_ids = d.pop("agent_ids")
        for agent_ids_item_data in _agent_ids:
            agent_ids_item = UUID(agent_ids_item_data)

            agent_ids.append(agent_ids_item)

        confirm = d.pop("confirm")

        deliver_handovers = d.pop("deliver_handovers", UNSET)

        entrypoint = d.pop("entrypoint", UNSET)

        _arguments = d.pop("arguments", UNSET)
        arguments: StartAgentProjectOperationArguments | Unset
        if isinstance(_arguments, Unset):
            arguments = UNSET
        else:
            arguments = StartAgentProjectOperationArguments.from_dict(_arguments)

        operation_key = d.pop("operation_key", UNSET)

        _build_id = d.pop("build_id", UNSET)
        build_id: UUID | Unset
        if isinstance(_build_id, Unset):
            build_id = UNSET
        else:
            build_id = UUID(_build_id)

        _review_id = d.pop("review_id", UNSET)
        review_id: UUID | Unset
        if isinstance(_review_id, Unset):
            review_id = UNSET
        else:
            review_id = UUID(_review_id)

        agent_keys = cast(list[str], d.pop("agent_keys", UNSET))

        start_agent_project_operation = cls(
            snapshot_id=snapshot_id,
            agent_ids=agent_ids,
            confirm=confirm,
            deliver_handovers=deliver_handovers,
            entrypoint=entrypoint,
            arguments=arguments,
            operation_key=operation_key,
            build_id=build_id,
            review_id=review_id,
            agent_keys=agent_keys,
        )

        return start_agent_project_operation
