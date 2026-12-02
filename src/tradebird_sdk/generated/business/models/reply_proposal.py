from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.reply_proposal_status import ReplyProposalStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.reply_attachment import ReplyAttachment


T = TypeVar("T", bound="ReplyProposal")


@_attrs_define
class ReplyProposal:
    """
    Attributes:
        id (UUID):
        session_id (UUID):
        content (str):
        attachments (list[ReplyAttachment]):
        fingerprint (str):
        status (ReplyProposalStatus):
        created_at (datetime.datetime):
        message_id (UUID | Unset):
    """

    id: UUID
    session_id: UUID
    content: str
    attachments: list[ReplyAttachment]
    fingerprint: str
    status: ReplyProposalStatus
    created_at: datetime.datetime
    message_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        session_id = str(self.session_id)

        content = self.content

        attachments = []
        for attachments_item_data in self.attachments:
            attachments_item = attachments_item_data.to_dict()
            attachments.append(attachments_item)

        fingerprint = self.fingerprint

        status = self.status.value

        created_at = self.created_at.isoformat()

        message_id: str | Unset = UNSET
        if not isinstance(self.message_id, Unset):
            message_id = str(self.message_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "session_id": session_id,
                "content": content,
                "attachments": attachments,
                "fingerprint": fingerprint,
                "status": status,
                "created_at": created_at,
            }
        )
        if message_id is not UNSET:
            field_dict["message_id"] = message_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.reply_attachment import ReplyAttachment  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        session_id = UUID(d.pop("session_id"))

        content = d.pop("content")

        attachments = []
        _attachments = d.pop("attachments")
        for attachments_item_data in _attachments:
            attachments_item = ReplyAttachment.from_dict(attachments_item_data)

            attachments.append(attachments_item)

        fingerprint = d.pop("fingerprint")

        status = ReplyProposalStatus(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        _message_id = d.pop("message_id", UNSET)
        message_id: UUID | Unset
        if isinstance(_message_id, Unset):
            message_id = UNSET
        else:
            message_id = UUID(_message_id)

        reply_proposal = cls(
            id=id,
            session_id=session_id,
            content=content,
            attachments=attachments,
            fingerprint=fingerprint,
            status=status,
            created_at=created_at,
            message_id=message_id,
        )

        return reply_proposal
