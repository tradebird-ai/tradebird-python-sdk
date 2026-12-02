from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="SourceItem")


@_attrs_define
class SourceItem:
    """
    Attributes:
        id (str):
        title (str):
        version (str):
        mime_type (str):
        container (bool):
    """

    id: str
    title: str
    version: str
    mime_type: str
    container: bool

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        title = self.title

        version = self.version

        mime_type = self.mime_type

        container = self.container

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "title": title,
                "version": version,
                "mime_type": mime_type,
                "container": container,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id")

        title = d.pop("title")

        version = d.pop("version")

        mime_type = d.pop("mime_type")

        container = d.pop("container")

        source_item = cls(
            id=id,
            title=title,
            version=version,
            mime_type=mime_type,
            container=container,
        )

        return source_item
