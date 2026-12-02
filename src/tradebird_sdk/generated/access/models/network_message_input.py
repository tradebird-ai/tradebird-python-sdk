from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.network_feedback_input import NetworkFeedbackInput


T = TypeVar("T", bound="NetworkMessageInput")


@_attrs_define
class NetworkMessageInput:
    """With context_token supply both company_slug and conversation_id for anonymous continuation or explicit consent-bound
    adoption. Otherwise supply exactly one target, company_slug for a new identified conversation or conversation_id for
    a reply. No caller-selected tenant, agent, user, qualification or delivery authority.

        Attributes:
            message (str):
            request_key (str):
            context_token (str | Unset): Secret for an anonymous conversation. Supply it with company_slug and
                conversation_id to continue anonymously, even after signing in. To carry the conversation into an identified
                request, sign in and set share_contact=true only after the buyer explicitly agrees to share their identity.
            company_slug (str | Unset):
            conversation_id (UUID | Unset):
            share_contact (bool | Unset): Share the authenticated buyer's identity only with this company after their
                authorization. Connecting alone is not sharing.
            feedback (NetworkFeedbackInput | Unset):
    """

    message: str
    request_key: str
    context_token: str | Unset = UNSET
    company_slug: str | Unset = UNSET
    conversation_id: UUID | Unset = UNSET
    share_contact: bool | Unset = UNSET
    feedback: NetworkFeedbackInput | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        message = self.message

        request_key = self.request_key

        context_token = self.context_token

        company_slug = self.company_slug

        conversation_id: str | Unset = UNSET
        if not isinstance(self.conversation_id, Unset):
            conversation_id = str(self.conversation_id)

        share_contact = self.share_contact

        feedback: dict[str, Any] | Unset = UNSET
        if not isinstance(self.feedback, Unset):
            feedback = self.feedback.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "message": message,
                "request_key": request_key,
            }
        )
        if context_token is not UNSET:
            field_dict["context_token"] = context_token
        if company_slug is not UNSET:
            field_dict["company_slug"] = company_slug
        if conversation_id is not UNSET:
            field_dict["conversation_id"] = conversation_id
        if share_contact is not UNSET:
            field_dict["share_contact"] = share_contact
        if feedback is not UNSET:
            field_dict["feedback"] = feedback

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.network_feedback_input import NetworkFeedbackInput  # noqa: PLC0415

        d = dict(src_dict)
        message = d.pop("message")

        request_key = d.pop("request_key")

        context_token = d.pop("context_token", UNSET)

        company_slug = d.pop("company_slug", UNSET)

        _conversation_id = d.pop("conversation_id", UNSET)
        conversation_id: UUID | Unset
        if isinstance(_conversation_id, Unset):
            conversation_id = UNSET
        else:
            conversation_id = UUID(_conversation_id)

        share_contact = d.pop("share_contact", UNSET)

        _feedback = d.pop("feedback", UNSET)
        feedback: NetworkFeedbackInput | Unset
        if isinstance(_feedback, Unset):
            feedback = UNSET
        else:
            feedback = NetworkFeedbackInput.from_dict(_feedback)

        network_message_input = cls(
            message=message,
            request_key=request_key,
            context_token=context_token,
            company_slug=company_slug,
            conversation_id=conversation_id,
            share_contact=share_contact,
            feedback=feedback,
        )

        return network_message_input
