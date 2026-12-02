from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.network_page_link import NetworkPageLink
    from ..models.network_tool_description import NetworkToolDescription


T = TypeVar("T", bound="NetworkAgent")


@_attrs_define
class NetworkAgent:
    """
    Attributes:
        id (UUID):
        version (UUID):
        name (str):
        url (str):
        pages (list[NetworkPageLink]):
        tools (list[NetworkToolDescription]):
        published_at (datetime.datetime):
        anonymous_messages (bool | Unset): Whether public conversations are explicitly enabled.
    """

    id: UUID
    version: UUID
    name: str
    url: str
    pages: list[NetworkPageLink]
    tools: list[NetworkToolDescription]
    published_at: datetime.datetime
    anonymous_messages: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        version = str(self.version)

        name = self.name

        url = self.url

        pages = []
        for pages_item_data in self.pages:
            pages_item = pages_item_data.to_dict()
            pages.append(pages_item)

        tools = []
        for tools_item_data in self.tools:
            tools_item = tools_item_data.to_dict()
            tools.append(tools_item)

        published_at = self.published_at.isoformat()

        anonymous_messages = self.anonymous_messages

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "version": version,
                "name": name,
                "url": url,
                "pages": pages,
                "tools": tools,
                "published_at": published_at,
            }
        )
        if anonymous_messages is not UNSET:
            field_dict["anonymous_messages"] = anonymous_messages

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.network_page_link import NetworkPageLink  # noqa: PLC0415
        from ..models.network_tool_description import NetworkToolDescription  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        version = UUID(d.pop("version"))

        name = d.pop("name")

        url = d.pop("url")

        pages = []
        _pages = d.pop("pages")
        for pages_item_data in _pages:
            pages_item = NetworkPageLink.from_dict(pages_item_data)

            pages.append(pages_item)

        tools = []
        _tools = d.pop("tools")
        for tools_item_data in _tools:
            tools_item = NetworkToolDescription.from_dict(tools_item_data)

            tools.append(tools_item)

        published_at = datetime.datetime.fromisoformat(d.pop("published_at"))

        anonymous_messages = d.pop("anonymous_messages", UNSET)

        network_agent = cls(
            id=id,
            version=version,
            name=name,
            url=url,
            pages=pages,
            tools=tools,
            published_at=published_at,
            anonymous_messages=anonymous_messages,
        )

        return network_agent
