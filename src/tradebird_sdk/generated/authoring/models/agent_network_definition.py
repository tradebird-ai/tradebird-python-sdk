from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_network_definition_knowledge_access import (
        AgentNetworkDefinitionKnowledgeAccess,
    )
    from ..models.network_media import NetworkMedia
    from ..models.network_page import NetworkPage
    from ..models.network_sharing_rule import NetworkSharingRule
    from ..models.network_tool import NetworkTool


T = TypeVar("T", bound="AgentNetworkDefinition")


@_attrs_define
class AgentNetworkDefinition:
    """Explicit reviewed network exports and sharing rules on an agent revision. Omitted configuration leaves existing
    behavior unchanged. Source project files, private instructions and original documents are never exported implicitly.

        Attributes:
            rules (list[NetworkSharingRule]):
            pages (list[NetworkPage]):
            media (list[NetworkMedia]):
            tools (list[NetworkTool]):
            knowledge_access (AgentNetworkDefinitionKnowledgeAccess):
            anonymous_messages (bool | Unset): Explicit opt-in, disabled when omitted. Allow unauthenticated buyers to
                converse using public information through a secret continuation. Does not grant protected knowledge, workspace
                access or permission to send notifications.
    """

    rules: list[NetworkSharingRule]
    pages: list[NetworkPage]
    media: list[NetworkMedia]
    tools: list[NetworkTool]
    knowledge_access: AgentNetworkDefinitionKnowledgeAccess
    anonymous_messages: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        rules = []
        for rules_item_data in self.rules:
            rules_item = rules_item_data.to_dict()
            rules.append(rules_item)

        pages = []
        for pages_item_data in self.pages:
            pages_item = pages_item_data.to_dict()
            pages.append(pages_item)

        media = []
        for media_item_data in self.media:
            media_item = media_item_data.to_dict()
            media.append(media_item)

        tools = []
        for tools_item_data in self.tools:
            tools_item = tools_item_data.to_dict()
            tools.append(tools_item)

        knowledge_access = self.knowledge_access.to_dict()

        anonymous_messages = self.anonymous_messages

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "rules": rules,
                "pages": pages,
                "media": media,
                "tools": tools,
                "knowledge_access": knowledge_access,
            }
        )
        if anonymous_messages is not UNSET:
            field_dict["anonymous_messages"] = anonymous_messages

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_network_definition_knowledge_access import (
            AgentNetworkDefinitionKnowledgeAccess,  # noqa: PLC0415
        )
        from ..models.network_media import NetworkMedia  # noqa: PLC0415
        from ..models.network_page import NetworkPage  # noqa: PLC0415
        from ..models.network_sharing_rule import NetworkSharingRule  # noqa: PLC0415
        from ..models.network_tool import NetworkTool  # noqa: PLC0415

        d = dict(src_dict)
        rules = []
        _rules = d.pop("rules")
        for rules_item_data in _rules:
            rules_item = NetworkSharingRule.from_dict(rules_item_data)

            rules.append(rules_item)

        pages = []
        _pages = d.pop("pages")
        for pages_item_data in _pages:
            pages_item = NetworkPage.from_dict(pages_item_data)

            pages.append(pages_item)

        media = []
        _media = d.pop("media")
        for media_item_data in _media:
            media_item = NetworkMedia.from_dict(media_item_data)

            media.append(media_item)

        tools = []
        _tools = d.pop("tools")
        for tools_item_data in _tools:
            tools_item = NetworkTool.from_dict(tools_item_data)

            tools.append(tools_item)

        knowledge_access = AgentNetworkDefinitionKnowledgeAccess.from_dict(
            d.pop("knowledge_access")
        )

        anonymous_messages = d.pop("anonymous_messages", UNSET)

        agent_network_definition = cls(
            rules=rules,
            pages=pages,
            media=media,
            tools=tools,
            knowledge_access=knowledge_access,
            anonymous_messages=anonymous_messages,
        )

        return agent_network_definition
