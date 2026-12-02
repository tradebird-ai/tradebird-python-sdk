from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.agent_project_operation_image_state import AgentProjectOperationImageState
from ..models.agent_project_operation_kind import AgentProjectOperationKind
from ..models.agent_project_operation_state import AgentProjectOperationState
from ..models.authoring_preparation_stage import AuthoringPreparationStage
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_checks import AgentChecks
    from ..models.authoring_build_failure import AuthoringBuildFailure
    from ..models.authoring_handover_delivery import AuthoringHandoverDelivery
    from ..models.authoring_publication import AuthoringPublication


T = TypeVar("T", bound="AgentProjectOperation")


@_attrs_define
class AgentProjectOperation:
    """
    Attributes:
        id (UUID):
        kind (AgentProjectOperationKind):
        state (AgentProjectOperationState):
        summary (str):
        handover_deliveries (list[AuthoringHandoverDelivery] | Unset):
        checks (AgentChecks | Unset):
        failure (AuthoringBuildFailure | Unset): Bounded private build diagnostics, visible only through the authorized
            job status. Log output is untrusted project content.
        stage (AuthoringPreparationStage | Unset):
        snapshot_id (UUID | Unset):
        stop_requested (bool | Unset):
        image_digest (str | Unset):
        size_bytes (int | Unset):
        image_state (AgentProjectOperationImageState | Unset):
        agent_run_id (UUID | Unset): The agent run ID for the test, when present. Use it to read the run and its
            available result.
        publication (AuthoringPublication | Unset):
    """

    id: UUID
    kind: AgentProjectOperationKind
    state: AgentProjectOperationState
    summary: str
    handover_deliveries: list[AuthoringHandoverDelivery] | Unset = UNSET
    checks: AgentChecks | Unset = UNSET
    failure: AuthoringBuildFailure | Unset = UNSET
    stage: AuthoringPreparationStage | Unset = UNSET
    snapshot_id: UUID | Unset = UNSET
    stop_requested: bool | Unset = UNSET
    image_digest: str | Unset = UNSET
    size_bytes: int | Unset = UNSET
    image_state: AgentProjectOperationImageState | Unset = UNSET
    agent_run_id: UUID | Unset = UNSET
    publication: AuthoringPublication | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        kind = self.kind.value

        state = self.state.value

        summary = self.summary

        handover_deliveries: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.handover_deliveries, Unset):
            handover_deliveries = []
            for handover_deliveries_item_data in self.handover_deliveries:
                handover_deliveries_item = handover_deliveries_item_data.to_dict()
                handover_deliveries.append(handover_deliveries_item)

        checks: dict[str, Any] | Unset = UNSET
        if not isinstance(self.checks, Unset):
            checks = self.checks.to_dict()

        failure: dict[str, Any] | Unset = UNSET
        if not isinstance(self.failure, Unset):
            failure = self.failure.to_dict()

        stage: str | Unset = UNSET
        if not isinstance(self.stage, Unset):
            stage = self.stage.value

        snapshot_id: str | Unset = UNSET
        if not isinstance(self.snapshot_id, Unset):
            snapshot_id = str(self.snapshot_id)

        stop_requested = self.stop_requested

        image_digest = self.image_digest

        size_bytes = self.size_bytes

        image_state: str | Unset = UNSET
        if not isinstance(self.image_state, Unset):
            image_state = self.image_state.value

        agent_run_id: str | Unset = UNSET
        if not isinstance(self.agent_run_id, Unset):
            agent_run_id = str(self.agent_run_id)

        publication: dict[str, Any] | Unset = UNSET
        if not isinstance(self.publication, Unset):
            publication = self.publication.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "state": state,
                "summary": summary,
            }
        )
        if handover_deliveries is not UNSET:
            field_dict["handover_deliveries"] = handover_deliveries
        if checks is not UNSET:
            field_dict["checks"] = checks
        if failure is not UNSET:
            field_dict["failure"] = failure
        if stage is not UNSET:
            field_dict["stage"] = stage
        if snapshot_id is not UNSET:
            field_dict["snapshot_id"] = snapshot_id
        if stop_requested is not UNSET:
            field_dict["stop_requested"] = stop_requested
        if image_digest is not UNSET:
            field_dict["image_digest"] = image_digest
        if size_bytes is not UNSET:
            field_dict["size_bytes"] = size_bytes
        if image_state is not UNSET:
            field_dict["image_state"] = image_state
        if agent_run_id is not UNSET:
            field_dict["agent_run_id"] = agent_run_id
        if publication is not UNSET:
            field_dict["publication"] = publication

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_checks import AgentChecks  # noqa: PLC0415
        from ..models.authoring_build_failure import AuthoringBuildFailure  # noqa: PLC0415
        from ..models.authoring_handover_delivery import AuthoringHandoverDelivery  # noqa: PLC0415
        from ..models.authoring_publication import AuthoringPublication  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        kind = AgentProjectOperationKind(d.pop("kind"))

        state = AgentProjectOperationState(d.pop("state"))

        summary = d.pop("summary")

        _handover_deliveries = d.pop("handover_deliveries", UNSET)
        handover_deliveries: list[AuthoringHandoverDelivery] | Unset = UNSET
        if _handover_deliveries is not UNSET:
            handover_deliveries = []
            for handover_deliveries_item_data in _handover_deliveries:
                handover_deliveries_item = AuthoringHandoverDelivery.from_dict(
                    handover_deliveries_item_data
                )

                handover_deliveries.append(handover_deliveries_item)

        _checks = d.pop("checks", UNSET)
        checks: AgentChecks | Unset
        if isinstance(_checks, Unset):
            checks = UNSET
        else:
            checks = AgentChecks.from_dict(_checks)

        _failure = d.pop("failure", UNSET)
        failure: AuthoringBuildFailure | Unset
        if isinstance(_failure, Unset):
            failure = UNSET
        else:
            failure = AuthoringBuildFailure.from_dict(_failure)

        _stage = d.pop("stage", UNSET)
        stage: AuthoringPreparationStage | Unset
        if isinstance(_stage, Unset):
            stage = UNSET
        else:
            stage = AuthoringPreparationStage(_stage)

        _snapshot_id = d.pop("snapshot_id", UNSET)
        snapshot_id: UUID | Unset
        if isinstance(_snapshot_id, Unset):
            snapshot_id = UNSET
        else:
            snapshot_id = UUID(_snapshot_id)

        stop_requested = d.pop("stop_requested", UNSET)

        image_digest = d.pop("image_digest", UNSET)

        size_bytes = d.pop("size_bytes", UNSET)

        _image_state = d.pop("image_state", UNSET)
        image_state: AgentProjectOperationImageState | Unset
        if isinstance(_image_state, Unset):
            image_state = UNSET
        else:
            image_state = AgentProjectOperationImageState(_image_state)

        _agent_run_id = d.pop("agent_run_id", UNSET)
        agent_run_id: UUID | Unset
        if isinstance(_agent_run_id, Unset):
            agent_run_id = UNSET
        else:
            agent_run_id = UUID(_agent_run_id)

        _publication = d.pop("publication", UNSET)
        publication: AuthoringPublication | Unset
        if isinstance(_publication, Unset):
            publication = UNSET
        else:
            publication = AuthoringPublication.from_dict(_publication)

        agent_project_operation = cls(
            id=id,
            kind=kind,
            state=state,
            summary=summary,
            handover_deliveries=handover_deliveries,
            checks=checks,
            failure=failure,
            stage=stage,
            snapshot_id=snapshot_id,
            stop_requested=stop_requested,
            image_digest=image_digest,
            size_bytes=size_bytes,
            image_state=image_state,
            agent_run_id=agent_run_id,
            publication=publication,
        )

        return agent_project_operation
