from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.work_execution import WorkExecution
from ..models.work_purpose import WorkPurpose
from ..models.work_status import WorkStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.chat_model_choice import ChatModelChoice
    from ..models.work_event import WorkEvent
    from ..models.work_input_request import WorkInputRequest
    from ..models.work_operation import WorkOperation
    from ..models.work_pending import WorkPending
    from ..models.work_result import WorkResult
    from ..models.work_source_evidence import WorkSourceEvidence
    from ..models.work_update import WorkUpdate


T = TypeVar("T", bound="Work")


@_attrs_define
class Work:
    """
    Attributes:
        id (UUID):
        agent_id (UUID):
        status (WorkStatus):
        operations (list[WorkOperation]):
        updates (list[WorkUpdate]):
        events (list[WorkEvent]):
        child_ids (list[UUID]):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        sources (list[WorkSourceEvidence]):
        content_available (bool): False when current source access prevents disclosure of saved content.
        agent_name (str):
        chat_model (ChatModelChoice | Unset): Optional model choice for a human standard-agent conversation. Omission
            uses the published default. Funding and company restrictions remain unchanged; retries retain the choice.
        input_requests (list[WorkInputRequest] | Unset): Input requests associated with this run, including ones that
            can arrive while it is active.
        execution (WorkExecution | Unset): Execution location of the pinned code, not the work outcome.
        purpose (WorkPurpose | Unset):
        draft_id (UUID | Unset):
        revision_id (UUID | Unset):
        parent_id (UUID | Unset):
        conversation_id (UUID | Unset):
        result (WorkResult | Unset):
        pending (WorkPending | Unset):
    """

    id: UUID
    agent_id: UUID
    status: WorkStatus
    operations: list[WorkOperation]
    updates: list[WorkUpdate]
    events: list[WorkEvent]
    child_ids: list[UUID]
    created_at: datetime.datetime
    updated_at: datetime.datetime
    sources: list[WorkSourceEvidence]
    content_available: bool
    agent_name: str
    chat_model: ChatModelChoice | Unset = UNSET
    input_requests: list[WorkInputRequest] | Unset = UNSET
    execution: WorkExecution | Unset = UNSET
    purpose: WorkPurpose | Unset = UNSET
    draft_id: UUID | Unset = UNSET
    revision_id: UUID | Unset = UNSET
    parent_id: UUID | Unset = UNSET
    conversation_id: UUID | Unset = UNSET
    result: WorkResult | Unset = UNSET
    pending: WorkPending | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        agent_id = str(self.agent_id)

        status = self.status.value

        operations = []
        for operations_item_data in self.operations:
            operations_item = operations_item_data.to_dict()
            operations.append(operations_item)

        updates = []
        for updates_item_data in self.updates:
            updates_item = updates_item_data.to_dict()
            updates.append(updates_item)

        events = []
        for events_item_data in self.events:
            events_item = events_item_data.to_dict()
            events.append(events_item)

        child_ids = []
        for child_ids_item_data in self.child_ids:
            child_ids_item = str(child_ids_item_data)
            child_ids.append(child_ids_item)

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        sources = []
        for sources_item_data in self.sources:
            sources_item = sources_item_data.to_dict()
            sources.append(sources_item)

        content_available = self.content_available

        agent_name = self.agent_name

        chat_model: dict[str, Any] | Unset = UNSET
        if not isinstance(self.chat_model, Unset):
            chat_model = self.chat_model.to_dict()

        input_requests: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.input_requests, Unset):
            input_requests = []
            for input_requests_item_data in self.input_requests:
                input_requests_item = input_requests_item_data.to_dict()
                input_requests.append(input_requests_item)

        execution: str | Unset = UNSET
        if not isinstance(self.execution, Unset):
            execution = self.execution.value

        purpose: str | Unset = UNSET
        if not isinstance(self.purpose, Unset):
            purpose = self.purpose.value

        draft_id: str | Unset = UNSET
        if not isinstance(self.draft_id, Unset):
            draft_id = str(self.draft_id)

        revision_id: str | Unset = UNSET
        if not isinstance(self.revision_id, Unset):
            revision_id = str(self.revision_id)

        parent_id: str | Unset = UNSET
        if not isinstance(self.parent_id, Unset):
            parent_id = str(self.parent_id)

        conversation_id: str | Unset = UNSET
        if not isinstance(self.conversation_id, Unset):
            conversation_id = str(self.conversation_id)

        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()

        pending: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pending, Unset):
            pending = self.pending.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "agent_id": agent_id,
                "status": status,
                "operations": operations,
                "updates": updates,
                "events": events,
                "child_ids": child_ids,
                "created_at": created_at,
                "updated_at": updated_at,
                "sources": sources,
                "content_available": content_available,
                "agent_name": agent_name,
            }
        )
        if chat_model is not UNSET:
            field_dict["chat_model"] = chat_model
        if input_requests is not UNSET:
            field_dict["input_requests"] = input_requests
        if execution is not UNSET:
            field_dict["execution"] = execution
        if purpose is not UNSET:
            field_dict["purpose"] = purpose
        if draft_id is not UNSET:
            field_dict["draft_id"] = draft_id
        if revision_id is not UNSET:
            field_dict["revision_id"] = revision_id
        if parent_id is not UNSET:
            field_dict["parent_id"] = parent_id
        if conversation_id is not UNSET:
            field_dict["conversation_id"] = conversation_id
        if result is not UNSET:
            field_dict["result"] = result
        if pending is not UNSET:
            field_dict["pending"] = pending

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.chat_model_choice import ChatModelChoice  # noqa: PLC0415
        from ..models.work_event import WorkEvent  # noqa: PLC0415
        from ..models.work_input_request import WorkInputRequest  # noqa: PLC0415
        from ..models.work_operation import WorkOperation  # noqa: PLC0415
        from ..models.work_pending import WorkPending  # noqa: PLC0415
        from ..models.work_result import WorkResult  # noqa: PLC0415
        from ..models.work_source_evidence import WorkSourceEvidence  # noqa: PLC0415
        from ..models.work_update import WorkUpdate  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        agent_id = UUID(d.pop("agent_id"))

        status = WorkStatus(d.pop("status"))

        operations = []
        _operations = d.pop("operations")
        for operations_item_data in _operations:
            operations_item = WorkOperation.from_dict(operations_item_data)

            operations.append(operations_item)

        updates = []
        _updates = d.pop("updates")
        for updates_item_data in _updates:
            updates_item = WorkUpdate.from_dict(updates_item_data)

            updates.append(updates_item)

        events = []
        _events = d.pop("events")
        for events_item_data in _events:
            events_item = WorkEvent.from_dict(events_item_data)

            events.append(events_item)

        child_ids = []
        _child_ids = d.pop("child_ids")
        for child_ids_item_data in _child_ids:
            child_ids_item = UUID(child_ids_item_data)

            child_ids.append(child_ids_item)

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        sources = []
        _sources = d.pop("sources")
        for sources_item_data in _sources:
            sources_item = WorkSourceEvidence.from_dict(sources_item_data)

            sources.append(sources_item)

        content_available = d.pop("content_available")

        agent_name = d.pop("agent_name")

        _chat_model = d.pop("chat_model", UNSET)
        chat_model: ChatModelChoice | Unset
        if isinstance(_chat_model, Unset):
            chat_model = UNSET
        else:
            chat_model = ChatModelChoice.from_dict(_chat_model)

        _input_requests = d.pop("input_requests", UNSET)
        input_requests: list[WorkInputRequest] | Unset = UNSET
        if _input_requests is not UNSET:
            input_requests = []
            for input_requests_item_data in _input_requests:
                input_requests_item = WorkInputRequest.from_dict(input_requests_item_data)

                input_requests.append(input_requests_item)

        _execution = d.pop("execution", UNSET)
        execution: WorkExecution | Unset
        if isinstance(_execution, Unset):
            execution = UNSET
        else:
            execution = WorkExecution(_execution)

        _purpose = d.pop("purpose", UNSET)
        purpose: WorkPurpose | Unset
        if isinstance(_purpose, Unset):
            purpose = UNSET
        else:
            purpose = WorkPurpose(_purpose)

        _draft_id = d.pop("draft_id", UNSET)
        draft_id: UUID | Unset
        if isinstance(_draft_id, Unset):
            draft_id = UNSET
        else:
            draft_id = UUID(_draft_id)

        _revision_id = d.pop("revision_id", UNSET)
        revision_id: UUID | Unset
        if isinstance(_revision_id, Unset):
            revision_id = UNSET
        else:
            revision_id = UUID(_revision_id)

        _parent_id = d.pop("parent_id", UNSET)
        parent_id: UUID | Unset
        if isinstance(_parent_id, Unset):
            parent_id = UNSET
        else:
            parent_id = UUID(_parent_id)

        _conversation_id = d.pop("conversation_id", UNSET)
        conversation_id: UUID | Unset
        if isinstance(_conversation_id, Unset):
            conversation_id = UNSET
        else:
            conversation_id = UUID(_conversation_id)

        _result = d.pop("result", UNSET)
        result: WorkResult | Unset
        if isinstance(_result, Unset):
            result = UNSET
        else:
            result = WorkResult.from_dict(_result)

        _pending = d.pop("pending", UNSET)
        pending: WorkPending | Unset
        if isinstance(_pending, Unset):
            pending = UNSET
        else:
            pending = WorkPending.from_dict(_pending)

        work = cls(
            id=id,
            agent_id=agent_id,
            status=status,
            operations=operations,
            updates=updates,
            events=events,
            child_ids=child_ids,
            created_at=created_at,
            updated_at=updated_at,
            sources=sources,
            content_available=content_available,
            agent_name=agent_name,
            chat_model=chat_model,
            input_requests=input_requests,
            execution=execution,
            purpose=purpose,
            draft_id=draft_id,
            revision_id=revision_id,
            parent_id=parent_id,
            conversation_id=conversation_id,
            result=result,
            pending=pending,
        )

        return work
