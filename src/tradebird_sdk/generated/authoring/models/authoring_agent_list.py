from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.authoring_agent import AuthoringAgent
    from ..models.authoring_entrypoint import AuthoringEntrypoint
    from ..models.source_agent_definition import SourceAgentDefinition


T = TypeVar("T", bound="AuthoringAgentList")


@_attrs_define
class AuthoringAgentList:
    """
    Attributes:
        data (list[AuthoringAgent]):
        recent_test_jobs (list[UUID] | Unset): Recent private preview jobs owned by the caller, newest first.
        build_id (UUID | Unset): Latest reusable build for this owner, snapshot and current build policy.
        snapshot_id (UUID | Unset):
        definitions (list[SourceAgentDefinition] | Unset):
        entrypoints (list[AuthoringEntrypoint] | Unset): Canonical published or preview agent IDs by installed
            entrypoint key. Merge these IDs into tradebird.json when continuing development locally; repository history is
            unchanged.
    """

    data: list[AuthoringAgent]
    recent_test_jobs: list[UUID] | Unset = UNSET
    build_id: UUID | Unset = UNSET
    snapshot_id: UUID | Unset = UNSET
    definitions: list[SourceAgentDefinition] | Unset = UNSET
    entrypoints: list[AuthoringEntrypoint] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        data = []
        for data_item_data in self.data:
            data_item = data_item_data.to_dict()
            data.append(data_item)

        recent_test_jobs: list[str] | Unset = UNSET
        if not isinstance(self.recent_test_jobs, Unset):
            recent_test_jobs = []
            for recent_test_jobs_item_data in self.recent_test_jobs:
                recent_test_jobs_item = str(recent_test_jobs_item_data)
                recent_test_jobs.append(recent_test_jobs_item)

        build_id: str | Unset = UNSET
        if not isinstance(self.build_id, Unset):
            build_id = str(self.build_id)

        snapshot_id: str | Unset = UNSET
        if not isinstance(self.snapshot_id, Unset):
            snapshot_id = str(self.snapshot_id)

        definitions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.definitions, Unset):
            definitions = []
            for definitions_item_data in self.definitions:
                definitions_item = definitions_item_data.to_dict()
                definitions.append(definitions_item)

        entrypoints: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.entrypoints, Unset):
            entrypoints = []
            for entrypoints_item_data in self.entrypoints:
                entrypoints_item = entrypoints_item_data.to_dict()
                entrypoints.append(entrypoints_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "data": data,
            }
        )
        if recent_test_jobs is not UNSET:
            field_dict["recent_test_jobs"] = recent_test_jobs
        if build_id is not UNSET:
            field_dict["build_id"] = build_id
        if snapshot_id is not UNSET:
            field_dict["snapshot_id"] = snapshot_id
        if definitions is not UNSET:
            field_dict["definitions"] = definitions
        if entrypoints is not UNSET:
            field_dict["entrypoints"] = entrypoints

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.authoring_agent import AuthoringAgent  # noqa: PLC0415
        from ..models.authoring_entrypoint import AuthoringEntrypoint  # noqa: PLC0415
        from ..models.source_agent_definition import SourceAgentDefinition  # noqa: PLC0415

        d = dict(src_dict)
        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = AuthoringAgent.from_dict(data_item_data)

            data.append(data_item)

        _recent_test_jobs = d.pop("recent_test_jobs", UNSET)
        recent_test_jobs: list[UUID] | Unset = UNSET
        if _recent_test_jobs is not UNSET:
            recent_test_jobs = []
            for recent_test_jobs_item_data in _recent_test_jobs:
                recent_test_jobs_item = UUID(recent_test_jobs_item_data)

                recent_test_jobs.append(recent_test_jobs_item)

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

        _definitions = d.pop("definitions", UNSET)
        definitions: list[SourceAgentDefinition] | Unset = UNSET
        if _definitions is not UNSET:
            definitions = []
            for definitions_item_data in _definitions:
                definitions_item = SourceAgentDefinition.from_dict(definitions_item_data)

                definitions.append(definitions_item)

        _entrypoints = d.pop("entrypoints", UNSET)
        entrypoints: list[AuthoringEntrypoint] | Unset = UNSET
        if _entrypoints is not UNSET:
            entrypoints = []
            for entrypoints_item_data in _entrypoints:
                entrypoints_item = AuthoringEntrypoint.from_dict(entrypoints_item_data)

                entrypoints.append(entrypoints_item)

        authoring_agent_list = cls(
            data=data,
            recent_test_jobs=recent_test_jobs,
            build_id=build_id,
            snapshot_id=snapshot_id,
            definitions=definitions,
            entrypoints=entrypoints,
        )

        return authoring_agent_list
