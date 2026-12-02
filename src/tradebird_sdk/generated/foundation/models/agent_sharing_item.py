from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.agent_sharing_item_kind import AgentSharingItemKind

T = TypeVar("T", bound="AgentSharingItem")


@_attrs_define
class AgentSharingItem:
    """
    Attributes:
        key (str):
        title (str):
        content_hash (str):
        kind (AgentSharingItemKind):
    """

    key: str
    title: str
    content_hash: str
    kind: AgentSharingItemKind

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        title = self.title

        content_hash = self.content_hash

        kind = self.kind.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "title": title,
                "content_hash": content_hash,
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        title = d.pop("title")

        content_hash = d.pop("content_hash")

        kind = AgentSharingItemKind(d.pop("kind"))

        agent_sharing_item = cls(
            key=key,
            title=title,
            content_hash=content_hash,
            kind=kind,
        )

        return agent_sharing_item
