from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.feedback_sentiment import FeedbackSentiment
from ..models.feedback_target_kind import FeedbackTargetKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_feedback_request_client_context import CreateFeedbackRequestClientContext


T = TypeVar("T", bound="CreateFeedbackRequest")


@_attrs_define
class CreateFeedbackRequest:
    """
    Attributes:
        target_kind (FeedbackTargetKind):
        conversation_id (UUID | Unset):
        message_id (UUID | Unset):
        sentiment (FeedbackSentiment | Unset):
        tags (list[str] | Unset):
        details (str | Unset):
        client_context (CreateFeedbackRequestClientContext | Unset):
    """

    target_kind: FeedbackTargetKind
    conversation_id: UUID | Unset = UNSET
    message_id: UUID | Unset = UNSET
    sentiment: FeedbackSentiment | Unset = UNSET
    tags: list[str] | Unset = UNSET
    details: str | Unset = UNSET
    client_context: CreateFeedbackRequestClientContext | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        target_kind = self.target_kind.value

        conversation_id: str | Unset = UNSET
        if not isinstance(self.conversation_id, Unset):
            conversation_id = str(self.conversation_id)

        message_id: str | Unset = UNSET
        if not isinstance(self.message_id, Unset):
            message_id = str(self.message_id)

        sentiment: str | Unset = UNSET
        if not isinstance(self.sentiment, Unset):
            sentiment = self.sentiment.value

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags

        details = self.details

        client_context: dict[str, Any] | Unset = UNSET
        if not isinstance(self.client_context, Unset):
            client_context = self.client_context.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "target_kind": target_kind,
            }
        )
        if conversation_id is not UNSET:
            field_dict["conversation_id"] = conversation_id
        if message_id is not UNSET:
            field_dict["message_id"] = message_id
        if sentiment is not UNSET:
            field_dict["sentiment"] = sentiment
        if tags is not UNSET:
            field_dict["tags"] = tags
        if details is not UNSET:
            field_dict["details"] = details
        if client_context is not UNSET:
            field_dict["client_context"] = client_context

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_feedback_request_client_context import (
            CreateFeedbackRequestClientContext,  # noqa: PLC0415
        )

        d = dict(src_dict)
        target_kind = FeedbackTargetKind(d.pop("target_kind"))

        _conversation_id = d.pop("conversation_id", UNSET)
        conversation_id: UUID | Unset
        if isinstance(_conversation_id, Unset):
            conversation_id = UNSET
        else:
            conversation_id = UUID(_conversation_id)

        _message_id = d.pop("message_id", UNSET)
        message_id: UUID | Unset
        if isinstance(_message_id, Unset):
            message_id = UNSET
        else:
            message_id = UUID(_message_id)

        _sentiment = d.pop("sentiment", UNSET)
        sentiment: FeedbackSentiment | Unset
        if isinstance(_sentiment, Unset):
            sentiment = UNSET
        else:
            sentiment = FeedbackSentiment(_sentiment)

        tags = cast(list[str], d.pop("tags", UNSET))

        details = d.pop("details", UNSET)

        _client_context = d.pop("client_context", UNSET)
        client_context: CreateFeedbackRequestClientContext | Unset
        if isinstance(_client_context, Unset):
            client_context = UNSET
        else:
            client_context = CreateFeedbackRequestClientContext.from_dict(_client_context)

        create_feedback_request = cls(
            target_kind=target_kind,
            conversation_id=conversation_id,
            message_id=message_id,
            sentiment=sentiment,
            tags=tags,
            details=details,
            client_context=client_context,
        )

        create_feedback_request.additional_properties = d
        return create_feedback_request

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
