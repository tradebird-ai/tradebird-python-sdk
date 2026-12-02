from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.supplier_inquiry_notification_route import SupplierInquiryNotificationRoute
from ..models.supplier_inquiry_progress import SupplierInquiryProgress
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.network_message_feedback_result import NetworkMessageFeedbackResult
    from ..models.supplier_inquiry_message import SupplierInquiryMessage


T = TypeVar("T", bound="SupplierInquiry")


@_attrs_define
class SupplierInquiry:
    """
    Attributes:
        id (UUID):
        progress (SupplierInquiryProgress):
        messages (list[SupplierInquiryMessage]): Latest 50 shared messages in chronological order. Private supplier work
            is excluded.
        continuation_path (str):
        company_slug (str | Unset): Current published company slug for voluntary conversation feedback. Not a permission
            or contact identity.
        feedback (NetworkMessageFeedbackResult | Unset):
        can_share_contact (bool | Unset): Whether the current originating buyer can explicitly share their own contact.
        contact_shared (bool | Unset): Whether the buyer has explicitly shared contact details.
        follow_up_queued (bool | Unset): Present while human input is pending. True only after a question or fallback
            notification is durably routed; not proof of delivery. When false, say the inquiry is saved but follow-up is not
            yet confirmed.
        notification_route (SupplierInquiryNotificationRoute | Unset): Present only when human follow-up is pending and
            an eligible route is known. Delivery is not guaranteed by this preference snapshot.
    """

    id: UUID
    progress: SupplierInquiryProgress
    messages: list[SupplierInquiryMessage]
    continuation_path: str
    company_slug: str | Unset = UNSET
    feedback: NetworkMessageFeedbackResult | Unset = UNSET
    can_share_contact: bool | Unset = UNSET
    contact_shared: bool | Unset = UNSET
    follow_up_queued: bool | Unset = UNSET
    notification_route: SupplierInquiryNotificationRoute | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        progress = self.progress.value

        messages = []
        for messages_item_data in self.messages:
            messages_item = messages_item_data.to_dict()
            messages.append(messages_item)

        continuation_path = self.continuation_path

        company_slug = self.company_slug

        feedback: dict[str, Any] | Unset = UNSET
        if not isinstance(self.feedback, Unset):
            feedback = self.feedback.to_dict()

        can_share_contact = self.can_share_contact

        contact_shared = self.contact_shared

        follow_up_queued = self.follow_up_queued

        notification_route: str | Unset = UNSET
        if not isinstance(self.notification_route, Unset):
            notification_route = self.notification_route.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "progress": progress,
                "messages": messages,
                "continuation_path": continuation_path,
            }
        )
        if company_slug is not UNSET:
            field_dict["company_slug"] = company_slug
        if feedback is not UNSET:
            field_dict["feedback"] = feedback
        if can_share_contact is not UNSET:
            field_dict["can_share_contact"] = can_share_contact
        if contact_shared is not UNSET:
            field_dict["contact_shared"] = contact_shared
        if follow_up_queued is not UNSET:
            field_dict["follow_up_queued"] = follow_up_queued
        if notification_route is not UNSET:
            field_dict["notification_route"] = notification_route

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.network_message_feedback_result import (
            NetworkMessageFeedbackResult,  # noqa: PLC0415
        )
        from ..models.supplier_inquiry_message import SupplierInquiryMessage  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        progress = SupplierInquiryProgress(d.pop("progress"))

        messages = []
        _messages = d.pop("messages")
        for messages_item_data in _messages:
            messages_item = SupplierInquiryMessage.from_dict(messages_item_data)

            messages.append(messages_item)

        continuation_path = d.pop("continuation_path")

        company_slug = d.pop("company_slug", UNSET)

        _feedback = d.pop("feedback", UNSET)
        feedback: NetworkMessageFeedbackResult | Unset
        if isinstance(_feedback, Unset):
            feedback = UNSET
        else:
            feedback = NetworkMessageFeedbackResult.from_dict(_feedback)

        can_share_contact = d.pop("can_share_contact", UNSET)

        contact_shared = d.pop("contact_shared", UNSET)

        follow_up_queued = d.pop("follow_up_queued", UNSET)

        _notification_route = d.pop("notification_route", UNSET)
        notification_route: SupplierInquiryNotificationRoute | Unset
        if isinstance(_notification_route, Unset):
            notification_route = UNSET
        else:
            notification_route = SupplierInquiryNotificationRoute(_notification_route)

        supplier_inquiry = cls(
            id=id,
            progress=progress,
            messages=messages,
            continuation_path=continuation_path,
            company_slug=company_slug,
            feedback=feedback,
            can_share_contact=can_share_contact,
            contact_shared=contact_shared,
            follow_up_queued=follow_up_queued,
            notification_route=notification_route,
        )

        return supplier_inquiry
