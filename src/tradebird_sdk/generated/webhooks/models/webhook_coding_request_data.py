from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.webhook_coding_request_data_state import WebhookCodingRequestDataState

T = TypeVar("T", bound="WebhookCodingRequestData")


@_attrs_define
class WebhookCodingRequestData:
    """Committed coding request identifiers and state. Retrieve the request through its scoped project/session API. No
    prompts, answers, source, traces, credentials or provider details are included.

        Attributes:
            project_id (UUID):
            builder_conversation_id (UUID):
            builder_turn_id (UUID):
            state (WebhookCodingRequestDataState):
    """

    project_id: UUID
    builder_conversation_id: UUID
    builder_turn_id: UUID
    state: WebhookCodingRequestDataState

    def to_dict(self) -> dict[str, Any]:
        project_id = str(self.project_id)

        builder_conversation_id = str(self.builder_conversation_id)

        builder_turn_id = str(self.builder_turn_id)

        state = self.state.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "project_id": project_id,
                "builder_conversation_id": builder_conversation_id,
                "builder_turn_id": builder_turn_id,
                "state": state,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        project_id = UUID(d.pop("project_id"))

        builder_conversation_id = UUID(d.pop("builder_conversation_id"))

        builder_turn_id = UUID(d.pop("builder_turn_id"))

        state = WebhookCodingRequestDataState(d.pop("state"))

        webhook_coding_request_data = cls(
            project_id=project_id,
            builder_conversation_id=builder_conversation_id,
            builder_turn_id=builder_turn_id,
            state=state,
        )

        return webhook_coding_request_data
