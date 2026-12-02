from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.chat_model_choice_provider import ChatModelChoiceProvider

T = TypeVar("T", bound="ChatModelChoice")


@_attrs_define
class ChatModelChoice:
    """Optional model choice for a human standard-agent conversation. Omission uses the published default. Funding and
    company restrictions remain unchanged; retries retain the choice.

        Attributes:
            provider (ChatModelChoiceProvider):
            name (str):
    """

    provider: ChatModelChoiceProvider
    name: str

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider.value

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "provider": provider,
                "name": name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        provider = ChatModelChoiceProvider(d.pop("provider"))

        name = d.pop("name")

        chat_model_choice = cls(
            provider=provider,
            name=name,
        )

        return chat_model_choice
