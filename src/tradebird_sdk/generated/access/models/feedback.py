from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.feedback_object import FeedbackObject
from ..models.feedback_sentiment import FeedbackSentiment
from ..models.feedback_target_kind import FeedbackTargetKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.feedback_client_context import FeedbackClientContext


T = TypeVar("T", bound="Feedback")


@_attrs_define
class Feedback:
    """
    Attributes:
        object_ (FeedbackObject):
        id (UUID):
        target_kind (FeedbackTargetKind):
        sentiment (FeedbackSentiment | None):
        tags (list[str]):
        details (str):
        client_context (FeedbackClientContext):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        conversation_id (None | Unset | UUID):
        message_id (None | Unset | UUID):
    """

    object_: FeedbackObject
    id: UUID
    target_kind: FeedbackTargetKind
    sentiment: FeedbackSentiment | None
    tags: list[str]
    details: str
    client_context: FeedbackClientContext
    created_at: datetime.datetime
    updated_at: datetime.datetime
    conversation_id: None | Unset | UUID = UNSET
    message_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        target_kind = self.target_kind.value

        sentiment: None | str
        if isinstance(self.sentiment, FeedbackSentiment):
            sentiment = self.sentiment.value
        else:
            sentiment = self.sentiment

        tags = self.tags

        details = self.details

        client_context = self.client_context.to_dict()

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        conversation_id: None | str | Unset
        if isinstance(self.conversation_id, Unset):
            conversation_id = UNSET
        elif isinstance(self.conversation_id, UUID):
            conversation_id = str(self.conversation_id)
        else:
            conversation_id = self.conversation_id

        message_id: None | str | Unset
        if isinstance(self.message_id, Unset):
            message_id = UNSET
        elif isinstance(self.message_id, UUID):
            message_id = str(self.message_id)
        else:
            message_id = self.message_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "target_kind": target_kind,
                "sentiment": sentiment,
                "tags": tags,
                "details": details,
                "client_context": client_context,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if conversation_id is not UNSET:
            field_dict["conversation_id"] = conversation_id
        if message_id is not UNSET:
            field_dict["message_id"] = message_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.feedback_client_context import FeedbackClientContext  # noqa: PLC0415

        d = dict(src_dict)
        object_ = FeedbackObject(d.pop("object"))

        id = UUID(d.pop("id"))

        target_kind = FeedbackTargetKind(d.pop("target_kind"))

        def _parse_sentiment(data: object) -> FeedbackSentiment | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sentiment_type_1 = FeedbackSentiment(data)

                return sentiment_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(FeedbackSentiment | None, data)

        sentiment = _parse_sentiment(d.pop("sentiment"))

        tags = cast(list[str], d.pop("tags"))

        details = d.pop("details")

        client_context = FeedbackClientContext.from_dict(d.pop("client_context"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_conversation_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                conversation_id_type_0 = UUID(data)

                return conversation_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        conversation_id = _parse_conversation_id(d.pop("conversation_id", UNSET))

        def _parse_message_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                message_id_type_0 = UUID(data)

                return message_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        message_id = _parse_message_id(d.pop("message_id", UNSET))

        feedback = cls(
            object_=object_,
            id=id,
            target_kind=target_kind,
            sentiment=sentiment,
            tags=tags,
            details=details,
            client_context=client_context,
            created_at=created_at,
            updated_at=updated_at,
            conversation_id=conversation_id,
            message_id=message_id,
        )

        feedback.additional_properties = d
        return feedback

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
