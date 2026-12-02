from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="NetworkMaterial")


@_attrs_define
class NetworkMaterial:
    """
    Attributes:
        version (UUID):
        path (str):
        url (str):
        content_type (str):
        content (str): Exact bytes of the bounded representation. Markdown is UTF-8.
        sha256 (str):
        sources (list[str]):
        published_at (datetime.datetime):
        title (str | Unset):
        observed_at (datetime.datetime | Unset):
        stale (bool | Unset): True only when this route explicitly permits a dated previous result while a new read is
            unavailable. Never label this as a fresh check.
    """

    version: UUID
    path: str
    url: str
    content_type: str
    content: str
    sha256: str
    sources: list[str]
    published_at: datetime.datetime
    title: str | Unset = UNSET
    observed_at: datetime.datetime | Unset = UNSET
    stale: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        version = str(self.version)

        path = self.path

        url = self.url

        content_type = self.content_type

        content = self.content

        sha256 = self.sha256

        sources = self.sources

        published_at = self.published_at.isoformat()

        title = self.title

        observed_at: str | Unset = UNSET
        if not isinstance(self.observed_at, Unset):
            observed_at = self.observed_at.isoformat()

        stale = self.stale

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "version": version,
                "path": path,
                "url": url,
                "content_type": content_type,
                "content": content,
                "sha256": sha256,
                "sources": sources,
                "published_at": published_at,
            }
        )
        if title is not UNSET:
            field_dict["title"] = title
        if observed_at is not UNSET:
            field_dict["observed_at"] = observed_at
        if stale is not UNSET:
            field_dict["stale"] = stale

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        version = UUID(d.pop("version"))

        path = d.pop("path")

        url = d.pop("url")

        content_type = d.pop("content_type")

        content = d.pop("content")

        sha256 = d.pop("sha256")

        sources = cast(list[str], d.pop("sources"))

        published_at = datetime.datetime.fromisoformat(d.pop("published_at"))

        title = d.pop("title", UNSET)

        _observed_at = d.pop("observed_at", UNSET)
        observed_at: datetime.datetime | Unset
        if isinstance(_observed_at, Unset):
            observed_at = UNSET
        else:
            observed_at = datetime.datetime.fromisoformat(_observed_at)

        stale = d.pop("stale", UNSET)

        network_material = cls(
            version=version,
            path=path,
            url=url,
            content_type=content_type,
            content=content,
            sha256=sha256,
            sources=sources,
            published_at=published_at,
            title=title,
            observed_at=observed_at,
            stale=stale,
        )

        return network_material
