from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.network_page_link_kind import NetworkPageLinkKind

T = TypeVar("T", bound="NetworkPageLink")


@_attrs_define
class NetworkPageLink:
    """
    Attributes:
        path (str):
        title (str):
        description (str):
        url (str):
        kind (NetworkPageLinkKind):
    """

    path: str
    title: str
    description: str
    url: str
    kind: NetworkPageLinkKind

    def to_dict(self) -> dict[str, Any]:
        path = self.path

        title = self.title

        description = self.description

        url = self.url

        kind = self.kind.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "path": path,
                "title": title,
                "description": description,
                "url": url,
                "kind": kind,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        path = d.pop("path")

        title = d.pop("title")

        description = d.pop("description")

        url = d.pop("url")

        kind = NetworkPageLinkKind(d.pop("kind"))

        network_page_link = cls(
            path=path,
            title=title,
            description=description,
            url=url,
            kind=kind,
        )

        return network_page_link
