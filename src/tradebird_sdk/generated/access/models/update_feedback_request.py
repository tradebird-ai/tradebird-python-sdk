from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.feedback_sentiment import FeedbackSentiment
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_feedback_request_client_context import UpdateFeedbackRequestClientContext


T = TypeVar("T", bound="UpdateFeedbackRequest")


@_attrs_define
class UpdateFeedbackRequest:
    """
    Attributes:
        sentiment (FeedbackSentiment | Unset):
        tags (list[str] | Unset):
        details (str | Unset):
        client_context (UpdateFeedbackRequestClientContext | Unset):
    """

    sentiment: FeedbackSentiment | Unset = UNSET
    tags: list[str] | Unset = UNSET
    details: str | Unset = UNSET
    client_context: UpdateFeedbackRequestClientContext | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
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
        field_dict.update({})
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
        from ..models.update_feedback_request_client_context import (
            UpdateFeedbackRequestClientContext,  # noqa: PLC0415
        )

        d = dict(src_dict)
        _sentiment = d.pop("sentiment", UNSET)
        sentiment: FeedbackSentiment | Unset
        if isinstance(_sentiment, Unset):
            sentiment = UNSET
        else:
            sentiment = FeedbackSentiment(_sentiment)

        tags = cast(list[str], d.pop("tags", UNSET))

        details = d.pop("details", UNSET)

        _client_context = d.pop("client_context", UNSET)
        client_context: UpdateFeedbackRequestClientContext | Unset
        if isinstance(_client_context, Unset):
            client_context = UNSET
        else:
            client_context = UpdateFeedbackRequestClientContext.from_dict(_client_context)

        update_feedback_request = cls(
            sentiment=sentiment,
            tags=tags,
            details=details,
            client_context=client_context,
        )

        update_feedback_request.additional_properties = d
        return update_feedback_request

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
