from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.agent_checks_state import AgentChecksState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_check_case import AgentCheckCase


T = TypeVar("T", bound="AgentChecks")


@_attrs_define
class AgentChecks:
    """
    Attributes:
        state (AgentChecksState):
        cases (list[AgentCheckCase]):
        job_id (UUID | Unset):
        build_id (UUID | Unset):
        snapshot_id (UUID | Unset):
        agent_key (str | Unset):
    """

    state: AgentChecksState
    cases: list[AgentCheckCase]
    job_id: UUID | Unset = UNSET
    build_id: UUID | Unset = UNSET
    snapshot_id: UUID | Unset = UNSET
    agent_key: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        state = self.state.value

        cases = []
        for cases_item_data in self.cases:
            cases_item = cases_item_data.to_dict()
            cases.append(cases_item)

        job_id: str | Unset = UNSET
        if not isinstance(self.job_id, Unset):
            job_id = str(self.job_id)

        build_id: str | Unset = UNSET
        if not isinstance(self.build_id, Unset):
            build_id = str(self.build_id)

        snapshot_id: str | Unset = UNSET
        if not isinstance(self.snapshot_id, Unset):
            snapshot_id = str(self.snapshot_id)

        agent_key = self.agent_key

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "state": state,
                "cases": cases,
            }
        )
        if job_id is not UNSET:
            field_dict["job_id"] = job_id
        if build_id is not UNSET:
            field_dict["build_id"] = build_id
        if snapshot_id is not UNSET:
            field_dict["snapshot_id"] = snapshot_id
        if agent_key is not UNSET:
            field_dict["agent_key"] = agent_key

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_check_case import AgentCheckCase  # noqa: PLC0415

        d = dict(src_dict)
        state = AgentChecksState(d.pop("state"))

        cases = []
        _cases = d.pop("cases")
        for cases_item_data in _cases:
            cases_item = AgentCheckCase.from_dict(cases_item_data)

            cases.append(cases_item)

        _job_id = d.pop("job_id", UNSET)
        job_id: UUID | Unset
        if isinstance(_job_id, Unset):
            job_id = UNSET
        else:
            job_id = UUID(_job_id)

        _build_id = d.pop("build_id", UNSET)
        build_id: UUID | Unset
        if isinstance(_build_id, Unset):
            build_id = UNSET
        else:
            build_id = UUID(_build_id)

        _snapshot_id = d.pop("snapshot_id", UNSET)
        snapshot_id: UUID | Unset
        if isinstance(_snapshot_id, Unset):
            snapshot_id = UNSET
        else:
            snapshot_id = UUID(_snapshot_id)

        agent_key = d.pop("agent_key", UNSET)

        agent_checks = cls(
            state=state,
            cases=cases,
            job_id=job_id,
            build_id=build_id,
            snapshot_id=snapshot_id,
            agent_key=agent_key,
        )

        return agent_checks
