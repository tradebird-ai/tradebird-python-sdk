from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.approval_share_knowledge_recipient_request import (
        ApprovalShareKnowledgeRecipientRequest,
    )


T = TypeVar("T", bound="CreateShareKnowledgeApprovalRequest")


@_attrs_define
class CreateShareKnowledgeApprovalRequest:
    """
    Attributes:
        knowledge_id (UUID):
        knowledge_version_id (UUID):
        recipients (list[ApprovalShareKnowledgeRecipientRequest]):
        approver_user_id (UUID | Unset): Required for company keys. Select a current colleague with source write access
            and participation in any private session. Human credentials omit this field and retain their own approval.
            Preparing never shares data.
    """

    knowledge_id: UUID
    knowledge_version_id: UUID
    recipients: list[ApprovalShareKnowledgeRecipientRequest]
    approver_user_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        knowledge_id = str(self.knowledge_id)

        knowledge_version_id = str(self.knowledge_version_id)

        recipients = []
        for recipients_item_data in self.recipients:
            recipients_item = recipients_item_data.to_dict()
            recipients.append(recipients_item)

        approver_user_id: str | Unset = UNSET
        if not isinstance(self.approver_user_id, Unset):
            approver_user_id = str(self.approver_user_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "knowledge_id": knowledge_id,
                "knowledge_version_id": knowledge_version_id,
                "recipients": recipients,
            }
        )
        if approver_user_id is not UNSET:
            field_dict["approver_user_id"] = approver_user_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.approval_share_knowledge_recipient_request import (
            ApprovalShareKnowledgeRecipientRequest,  # noqa: PLC0415
        )

        d = dict(src_dict)
        knowledge_id = UUID(d.pop("knowledge_id"))

        knowledge_version_id = UUID(d.pop("knowledge_version_id"))

        recipients = []
        _recipients = d.pop("recipients")
        for recipients_item_data in _recipients:
            recipients_item = ApprovalShareKnowledgeRecipientRequest.from_dict(recipients_item_data)

            recipients.append(recipients_item)

        _approver_user_id = d.pop("approver_user_id", UNSET)
        approver_user_id: UUID | Unset
        if isinstance(_approver_user_id, Unset):
            approver_user_id = UNSET
        else:
            approver_user_id = UUID(_approver_user_id)

        create_share_knowledge_approval_request = cls(
            knowledge_id=knowledge_id,
            knowledge_version_id=knowledge_version_id,
            recipients=recipients,
            approver_user_id=approver_user_id,
        )

        create_share_knowledge_approval_request.additional_properties = d
        return create_share_knowledge_approval_request

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
