from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.network_tool_input_arguments import NetworkToolInputArguments


T = TypeVar("T", bound="NetworkToolInput")


@_attrs_define
class NetworkToolInput:
    """Invoke the exact published company tool in the buyer's existing conversation or an explicitly anonymous context. For
    anonymous public capabilities supply context_token and use its context id as conversation_id. Current sharing and
    source rules still apply. An OAuth connection alone does not share identity. Arguments must match the inspected tool
    schema. Reuse the exact request key and payload after transport failure.

        Attributes:
            company_slug (str):
            conversation_id (UUID):
            key (str):
            version (str):
            request_key (UUID):
            arguments (NetworkToolInputArguments):
            context_token (str | Unset): Use only for anonymous continuation. Keep private; never put in URLs or supplier
                output.
    """

    company_slug: str
    conversation_id: UUID
    key: str
    version: str
    request_key: UUID
    arguments: NetworkToolInputArguments
    context_token: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        company_slug = self.company_slug

        conversation_id = str(self.conversation_id)

        key = self.key

        version = self.version

        request_key = str(self.request_key)

        arguments = self.arguments.to_dict()

        context_token = self.context_token

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "company_slug": company_slug,
                "conversation_id": conversation_id,
                "key": key,
                "version": version,
                "request_key": request_key,
                "arguments": arguments,
            }
        )
        if context_token is not UNSET:
            field_dict["context_token"] = context_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.network_tool_input_arguments import NetworkToolInputArguments  # noqa: PLC0415

        d = dict(src_dict)
        company_slug = d.pop("company_slug")

        conversation_id = UUID(d.pop("conversation_id"))

        key = d.pop("key")

        version = d.pop("version")

        request_key = UUID(d.pop("request_key"))

        arguments = NetworkToolInputArguments.from_dict(d.pop("arguments"))

        context_token = d.pop("context_token", UNSET)

        network_tool_input = cls(
            company_slug=company_slug,
            conversation_id=conversation_id,
            key=key,
            version=version,
            request_key=request_key,
            arguments=arguments,
            context_token=context_token,
        )

        return network_tool_input
