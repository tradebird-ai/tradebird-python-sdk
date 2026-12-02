from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.message_object import MessageObject
from ..models.message_role import MessageRole
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.feedback import Feedback
    from ..models.message_attachment import MessageAttachment
    from ..models.message_parts_type_0_item import MessagePartsType0Item
    from ..models.tool_call import ToolCall
    from ..models.tool_result import ToolResult


T = TypeVar("T", bound="Message")


@_attrs_define
class Message:
    """
    Attributes:
        object_ (MessageObject):
        id (UUID):
        conversation_id (UUID):
        role (MessageRole):
        content (str):
        created_at (datetime.datetime):
        parts (list[MessagePartsType0Item] | None | Unset): Ordered user-visible message parts. Prefer this over
            reconstructing order from content/tool fields.
        tool_calls (list[ToolCall] | None | Unset):
        tool_results (list[ToolResult] | None | Unset):
        attachments (list[MessageAttachment] | None | Unset):
        user_feedback (Feedback | None | Unset):
        model_provider (None | str | Unset):
        model (None | str | Unset):
        input_tokens (int | None | Unset):
        output_tokens (int | None | Unset):
        cache_read_tokens (int | None | Unset):
    """

    object_: MessageObject
    id: UUID
    conversation_id: UUID
    role: MessageRole
    content: str
    created_at: datetime.datetime
    parts: list[MessagePartsType0Item] | None | Unset = UNSET
    tool_calls: list[ToolCall] | None | Unset = UNSET
    tool_results: list[ToolResult] | None | Unset = UNSET
    attachments: list[MessageAttachment] | None | Unset = UNSET
    user_feedback: Feedback | None | Unset = UNSET
    model_provider: None | str | Unset = UNSET
    model: None | str | Unset = UNSET
    input_tokens: int | None | Unset = UNSET
    output_tokens: int | None | Unset = UNSET
    cache_read_tokens: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.feedback import Feedback  # noqa: PLC0415

        object_ = self.object_.value

        id = str(self.id)

        conversation_id = str(self.conversation_id)

        role = self.role.value

        content = self.content

        created_at = self.created_at.isoformat()

        parts: list[dict[str, Any]] | None | Unset
        if isinstance(self.parts, Unset):
            parts = UNSET
        elif isinstance(self.parts, list):
            parts = []
            for parts_type_0_item_data in self.parts:
                parts_type_0_item = parts_type_0_item_data.to_dict()
                parts.append(parts_type_0_item)

        else:
            parts = self.parts

        tool_calls: list[dict[str, Any]] | None | Unset
        if isinstance(self.tool_calls, Unset):
            tool_calls = UNSET
        elif isinstance(self.tool_calls, list):
            tool_calls = []
            for tool_calls_type_0_item_data in self.tool_calls:
                tool_calls_type_0_item = tool_calls_type_0_item_data.to_dict()
                tool_calls.append(tool_calls_type_0_item)

        else:
            tool_calls = self.tool_calls

        tool_results: list[dict[str, Any]] | None | Unset
        if isinstance(self.tool_results, Unset):
            tool_results = UNSET
        elif isinstance(self.tool_results, list):
            tool_results = []
            for tool_results_type_0_item_data in self.tool_results:
                tool_results_type_0_item = tool_results_type_0_item_data.to_dict()
                tool_results.append(tool_results_type_0_item)

        else:
            tool_results = self.tool_results

        attachments: list[dict[str, Any]] | None | Unset
        if isinstance(self.attachments, Unset):
            attachments = UNSET
        elif isinstance(self.attachments, list):
            attachments = []
            for attachments_type_0_item_data in self.attachments:
                attachments_type_0_item = attachments_type_0_item_data.to_dict()
                attachments.append(attachments_type_0_item)

        else:
            attachments = self.attachments

        user_feedback: dict[str, Any] | None | Unset
        if isinstance(self.user_feedback, Unset):
            user_feedback = UNSET
        elif isinstance(self.user_feedback, Feedback):
            user_feedback = self.user_feedback.to_dict()
        else:
            user_feedback = self.user_feedback

        model_provider: None | str | Unset
        if isinstance(self.model_provider, Unset):
            model_provider = UNSET
        else:
            model_provider = self.model_provider

        model: None | str | Unset
        if isinstance(self.model, Unset):
            model = UNSET
        else:
            model = self.model

        input_tokens: int | None | Unset
        if isinstance(self.input_tokens, Unset):
            input_tokens = UNSET
        else:
            input_tokens = self.input_tokens

        output_tokens: int | None | Unset
        if isinstance(self.output_tokens, Unset):
            output_tokens = UNSET
        else:
            output_tokens = self.output_tokens

        cache_read_tokens: int | None | Unset
        if isinstance(self.cache_read_tokens, Unset):
            cache_read_tokens = UNSET
        else:
            cache_read_tokens = self.cache_read_tokens

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "conversation_id": conversation_id,
                "role": role,
                "content": content,
                "created_at": created_at,
            }
        )
        if parts is not UNSET:
            field_dict["parts"] = parts
        if tool_calls is not UNSET:
            field_dict["tool_calls"] = tool_calls
        if tool_results is not UNSET:
            field_dict["tool_results"] = tool_results
        if attachments is not UNSET:
            field_dict["attachments"] = attachments
        if user_feedback is not UNSET:
            field_dict["user_feedback"] = user_feedback
        if model_provider is not UNSET:
            field_dict["model_provider"] = model_provider
        if model is not UNSET:
            field_dict["model"] = model
        if input_tokens is not UNSET:
            field_dict["input_tokens"] = input_tokens
        if output_tokens is not UNSET:
            field_dict["output_tokens"] = output_tokens
        if cache_read_tokens is not UNSET:
            field_dict["cache_read_tokens"] = cache_read_tokens

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.feedback import Feedback  # noqa: PLC0415
        from ..models.message_attachment import MessageAttachment  # noqa: PLC0415
        from ..models.message_parts_type_0_item import MessagePartsType0Item  # noqa: PLC0415
        from ..models.tool_call import ToolCall  # noqa: PLC0415
        from ..models.tool_result import ToolResult  # noqa: PLC0415

        d = dict(src_dict)
        object_ = MessageObject(d.pop("object"))

        id = UUID(d.pop("id"))

        conversation_id = UUID(d.pop("conversation_id"))

        role = MessageRole(d.pop("role"))

        content = d.pop("content")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        def _parse_parts(data: object) -> list[MessagePartsType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                parts_type_0 = []
                _parts_type_0 = data
                for parts_type_0_item_data in _parts_type_0:
                    parts_type_0_item = MessagePartsType0Item.from_dict(parts_type_0_item_data)

                    parts_type_0.append(parts_type_0_item)

                return parts_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MessagePartsType0Item] | None | Unset, data)

        parts = _parse_parts(d.pop("parts", UNSET))

        def _parse_tool_calls(data: object) -> list[ToolCall] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tool_calls_type_0 = []
                _tool_calls_type_0 = data
                for tool_calls_type_0_item_data in _tool_calls_type_0:
                    tool_calls_type_0_item = ToolCall.from_dict(tool_calls_type_0_item_data)

                    tool_calls_type_0.append(tool_calls_type_0_item)

                return tool_calls_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ToolCall] | None | Unset, data)

        tool_calls = _parse_tool_calls(d.pop("tool_calls", UNSET))

        def _parse_tool_results(data: object) -> list[ToolResult] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                tool_results_type_0 = []
                _tool_results_type_0 = data
                for tool_results_type_0_item_data in _tool_results_type_0:
                    tool_results_type_0_item = ToolResult.from_dict(tool_results_type_0_item_data)

                    tool_results_type_0.append(tool_results_type_0_item)

                return tool_results_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ToolResult] | None | Unset, data)

        tool_results = _parse_tool_results(d.pop("tool_results", UNSET))

        def _parse_attachments(data: object) -> list[MessageAttachment] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                attachments_type_0 = []
                _attachments_type_0 = data
                for attachments_type_0_item_data in _attachments_type_0:
                    attachments_type_0_item = MessageAttachment.from_dict(
                        attachments_type_0_item_data
                    )

                    attachments_type_0.append(attachments_type_0_item)

                return attachments_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MessageAttachment] | None | Unset, data)

        attachments = _parse_attachments(d.pop("attachments", UNSET))

        def _parse_user_feedback(data: object) -> Feedback | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                user_feedback_type_1 = Feedback.from_dict(data)

                return user_feedback_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(Feedback | None | Unset, data)

        user_feedback = _parse_user_feedback(d.pop("user_feedback", UNSET))

        def _parse_model_provider(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model_provider = _parse_model_provider(d.pop("model_provider", UNSET))

        def _parse_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model = _parse_model(d.pop("model", UNSET))

        def _parse_input_tokens(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        input_tokens = _parse_input_tokens(d.pop("input_tokens", UNSET))

        def _parse_output_tokens(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        output_tokens = _parse_output_tokens(d.pop("output_tokens", UNSET))

        def _parse_cache_read_tokens(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        cache_read_tokens = _parse_cache_read_tokens(d.pop("cache_read_tokens", UNSET))

        message = cls(
            object_=object_,
            id=id,
            conversation_id=conversation_id,
            role=role,
            content=content,
            created_at=created_at,
            parts=parts,
            tool_calls=tool_calls,
            tool_results=tool_results,
            attachments=attachments,
            user_feedback=user_feedback,
            model_provider=model_provider,
            model=model,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            cache_read_tokens=cache_read_tokens,
        )

        message.additional_properties = d
        return message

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
