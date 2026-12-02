from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.chat_model_choice import ChatModelChoice
    from ..models.create_agent_run_input_arguments import CreateAgentRunInputArguments
    from ..models.direct_connection_action import DirectConnectionAction
    from ..models.marketplace_turn_context import MarketplaceTurnContext
    from ..models.regional_context import RegionalContext


T = TypeVar("T", bound="CreateAgentRunInput")


@_attrs_define
class CreateAgentRunInput:
    """
    Attributes:
        agent_id (UUID):
        arguments (CreateAgentRunInputArguments):
        workspace_file_ids (list[UUID] | Unset): Selected saved parent-work files for a human-authorized standard
            specialist. Only available during internal delegation; copied into an isolated workspace with current source
            checks. Does not grant external sharing.
        connection_action (DirectConnectionAction | Unset): Execute this exact connector action in an agent run without
            a model turn. Use arguments {} and a standard agent. Check the run and operation status. If the action requires
            approval, use the agent run approval endpoint.
        regional_context (RegionalContext | Unset): Optional client regional hints, never identity, exact location or
            authority. Only used for the requesting person's root conversation.
        marketplace_context (MarketplaceTurnContext | Unset):
        document_ids (list[UUID] | Unset): Uploaded documents for runs started by a person using a standard agent,
            including explicit internal delegation. Tradebird checks access when the run starts and whenever it is read or
            resumed. External sharing requires separate authorization. This field is available only to human callers using
            standard agents.
        chat_model (ChatModelChoice | Unset): Optional model choice for a human standard-agent conversation. Omission
            uses the published default. Funding and company restrictions remain unchanged; retries retain the choice.
        operation_key (str | Unset): The key of a declared agent operation. Supply the arguments that operation expects.
        conversation_id (UUID | Unset):
    """

    agent_id: UUID
    arguments: CreateAgentRunInputArguments
    workspace_file_ids: list[UUID] | Unset = UNSET
    connection_action: DirectConnectionAction | Unset = UNSET
    regional_context: RegionalContext | Unset = UNSET
    marketplace_context: MarketplaceTurnContext | Unset = UNSET
    document_ids: list[UUID] | Unset = UNSET
    chat_model: ChatModelChoice | Unset = UNSET
    operation_key: str | Unset = UNSET
    conversation_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        agent_id = str(self.agent_id)

        arguments = self.arguments.to_dict()

        workspace_file_ids: list[str] | Unset = UNSET
        if not isinstance(self.workspace_file_ids, Unset):
            workspace_file_ids = []
            for workspace_file_ids_item_data in self.workspace_file_ids:
                workspace_file_ids_item = str(workspace_file_ids_item_data)
                workspace_file_ids.append(workspace_file_ids_item)

        connection_action: dict[str, Any] | Unset = UNSET
        if not isinstance(self.connection_action, Unset):
            connection_action = self.connection_action.to_dict()

        regional_context: dict[str, Any] | Unset = UNSET
        if not isinstance(self.regional_context, Unset):
            regional_context = self.regional_context.to_dict()

        marketplace_context: dict[str, Any] | Unset = UNSET
        if not isinstance(self.marketplace_context, Unset):
            marketplace_context = self.marketplace_context.to_dict()

        document_ids: list[str] | Unset = UNSET
        if not isinstance(self.document_ids, Unset):
            document_ids = []
            for document_ids_item_data in self.document_ids:
                document_ids_item = str(document_ids_item_data)
                document_ids.append(document_ids_item)

        chat_model: dict[str, Any] | Unset = UNSET
        if not isinstance(self.chat_model, Unset):
            chat_model = self.chat_model.to_dict()

        operation_key = self.operation_key

        conversation_id: str | Unset = UNSET
        if not isinstance(self.conversation_id, Unset):
            conversation_id = str(self.conversation_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "agent_id": agent_id,
                "arguments": arguments,
            }
        )
        if workspace_file_ids is not UNSET:
            field_dict["workspace_file_ids"] = workspace_file_ids
        if connection_action is not UNSET:
            field_dict["connection_action"] = connection_action
        if regional_context is not UNSET:
            field_dict["regional_context"] = regional_context
        if marketplace_context is not UNSET:
            field_dict["marketplace_context"] = marketplace_context
        if document_ids is not UNSET:
            field_dict["document_ids"] = document_ids
        if chat_model is not UNSET:
            field_dict["chat_model"] = chat_model
        if operation_key is not UNSET:
            field_dict["operation_key"] = operation_key
        if conversation_id is not UNSET:
            field_dict["conversation_id"] = conversation_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.chat_model_choice import ChatModelChoice  # noqa: PLC0415
        from ..models.create_agent_run_input_arguments import (
            CreateAgentRunInputArguments,  # noqa: PLC0415
        )
        from ..models.direct_connection_action import DirectConnectionAction  # noqa: PLC0415
        from ..models.marketplace_turn_context import MarketplaceTurnContext  # noqa: PLC0415
        from ..models.regional_context import RegionalContext  # noqa: PLC0415

        d = dict(src_dict)
        agent_id = UUID(d.pop("agent_id"))

        arguments = CreateAgentRunInputArguments.from_dict(d.pop("arguments"))

        _workspace_file_ids = d.pop("workspace_file_ids", UNSET)
        workspace_file_ids: list[UUID] | Unset = UNSET
        if _workspace_file_ids is not UNSET:
            workspace_file_ids = []
            for workspace_file_ids_item_data in _workspace_file_ids:
                workspace_file_ids_item = UUID(workspace_file_ids_item_data)

                workspace_file_ids.append(workspace_file_ids_item)

        _connection_action = d.pop("connection_action", UNSET)
        connection_action: DirectConnectionAction | Unset
        if isinstance(_connection_action, Unset):
            connection_action = UNSET
        else:
            connection_action = DirectConnectionAction.from_dict(_connection_action)

        _regional_context = d.pop("regional_context", UNSET)
        regional_context: RegionalContext | Unset
        if isinstance(_regional_context, Unset):
            regional_context = UNSET
        else:
            regional_context = RegionalContext.from_dict(_regional_context)

        _marketplace_context = d.pop("marketplace_context", UNSET)
        marketplace_context: MarketplaceTurnContext | Unset
        if isinstance(_marketplace_context, Unset):
            marketplace_context = UNSET
        else:
            marketplace_context = MarketplaceTurnContext.from_dict(_marketplace_context)

        _document_ids = d.pop("document_ids", UNSET)
        document_ids: list[UUID] | Unset = UNSET
        if _document_ids is not UNSET:
            document_ids = []
            for document_ids_item_data in _document_ids:
                document_ids_item = UUID(document_ids_item_data)

                document_ids.append(document_ids_item)

        _chat_model = d.pop("chat_model", UNSET)
        chat_model: ChatModelChoice | Unset
        if isinstance(_chat_model, Unset):
            chat_model = UNSET
        else:
            chat_model = ChatModelChoice.from_dict(_chat_model)

        operation_key = d.pop("operation_key", UNSET)

        _conversation_id = d.pop("conversation_id", UNSET)
        conversation_id: UUID | Unset
        if isinstance(_conversation_id, Unset):
            conversation_id = UNSET
        else:
            conversation_id = UUID(_conversation_id)

        create_agent_run_input = cls(
            agent_id=agent_id,
            arguments=arguments,
            workspace_file_ids=workspace_file_ids,
            connection_action=connection_action,
            regional_context=regional_context,
            marketplace_context=marketplace_context,
            document_ids=document_ids,
            chat_model=chat_model,
            operation_key=operation_key,
            conversation_id=conversation_id,
        )

        return create_agent_run_input
