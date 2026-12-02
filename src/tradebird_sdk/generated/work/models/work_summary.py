from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.work_status import WorkStatus
from ..models.work_summary_purpose import WorkSummaryPurpose
from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkSummary")


@_attrs_define
class WorkSummary:
    """
    Attributes:
        id (UUID):
        agent_id (UUID):
        agent_name (str):
        title (str):
        status (WorkStatus):
        purpose (WorkSummaryPurpose):
        content_available (bool):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        pending_count (int):
        uncertain (bool):
        has_results (bool):
        revision_id (UUID | Unset):
        draft_id (UUID | Unset):
        parent_id (UUID | Unset):
        conversation_id (UUID | Unset):
        progress (str | Unset):
    """

    id: UUID
    agent_id: UUID
    agent_name: str
    title: str
    status: WorkStatus
    purpose: WorkSummaryPurpose
    content_available: bool
    created_at: datetime.datetime
    updated_at: datetime.datetime
    pending_count: int
    uncertain: bool
    has_results: bool
    revision_id: UUID | Unset = UNSET
    draft_id: UUID | Unset = UNSET
    parent_id: UUID | Unset = UNSET
    conversation_id: UUID | Unset = UNSET
    progress: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        agent_id = str(self.agent_id)

        agent_name = self.agent_name

        title = self.title

        status = self.status.value

        purpose = self.purpose.value

        content_available = self.content_available

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        pending_count = self.pending_count

        uncertain = self.uncertain

        has_results = self.has_results

        revision_id: str | Unset = UNSET
        if not isinstance(self.revision_id, Unset):
            revision_id = str(self.revision_id)

        draft_id: str | Unset = UNSET
        if not isinstance(self.draft_id, Unset):
            draft_id = str(self.draft_id)

        parent_id: str | Unset = UNSET
        if not isinstance(self.parent_id, Unset):
            parent_id = str(self.parent_id)

        conversation_id: str | Unset = UNSET
        if not isinstance(self.conversation_id, Unset):
            conversation_id = str(self.conversation_id)

        progress = self.progress

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "agent_id": agent_id,
                "agent_name": agent_name,
                "title": title,
                "status": status,
                "purpose": purpose,
                "content_available": content_available,
                "created_at": created_at,
                "updated_at": updated_at,
                "pending_count": pending_count,
                "uncertain": uncertain,
                "has_results": has_results,
            }
        )
        if revision_id is not UNSET:
            field_dict["revision_id"] = revision_id
        if draft_id is not UNSET:
            field_dict["draft_id"] = draft_id
        if parent_id is not UNSET:
            field_dict["parent_id"] = parent_id
        if conversation_id is not UNSET:
            field_dict["conversation_id"] = conversation_id
        if progress is not UNSET:
            field_dict["progress"] = progress

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        agent_id = UUID(d.pop("agent_id"))

        agent_name = d.pop("agent_name")

        title = d.pop("title")

        status = WorkStatus(d.pop("status"))

        purpose = WorkSummaryPurpose(d.pop("purpose"))

        content_available = d.pop("content_available")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        pending_count = d.pop("pending_count")

        uncertain = d.pop("uncertain")

        has_results = d.pop("has_results")

        _revision_id = d.pop("revision_id", UNSET)
        revision_id: UUID | Unset
        if isinstance(_revision_id, Unset):
            revision_id = UNSET
        else:
            revision_id = UUID(_revision_id)

        _draft_id = d.pop("draft_id", UNSET)
        draft_id: UUID | Unset
        if isinstance(_draft_id, Unset):
            draft_id = UNSET
        else:
            draft_id = UUID(_draft_id)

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

        progress = d.pop("progress", UNSET)

        work_summary = cls(
            id=id,
            agent_id=agent_id,
            agent_name=agent_name,
            title=title,
            status=status,
            purpose=purpose,
            content_available=content_available,
            created_at=created_at,
            updated_at=updated_at,
            pending_count=pending_count,
            uncertain=uncertain,
            has_results=has_results,
            revision_id=revision_id,
            draft_id=draft_id,
            parent_id=parent_id,
            conversation_id=conversation_id,
            progress=progress,
        )

        return work_summary
