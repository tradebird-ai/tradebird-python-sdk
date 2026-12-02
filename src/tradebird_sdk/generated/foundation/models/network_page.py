from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.network_page_kind import NetworkPageKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.network_access import NetworkAccess


T = TypeVar("T", bound="NetworkPage")


@_attrs_define
class NetworkPage:
    """Canonical relative route. Static/snapshot pages contain approved Markdown; live pages reference an explicitly
    declared read handler. Only public source citations appear in the published projection.

        Attributes:
            path (str):
            title (str):
            description (str):
            kind (NetworkPageKind):
            access (NetworkAccess): Per-item buyer requirements in addition to current resource permissions. Qualified
                access requires a rule. Approved access requires an exact human grant and may also require a qualification rule.
                Caller claims never supply authority.
            sources (list[str]):
            markdown (str | Unset):
            handler (str | Unset):
            cache_seconds (int | Unset):  Default: 0.
            stale_seconds (int | Unset):  Default: 0.
            observed_at (datetime.datetime | Unset):
            source_bindings (list[str] | Unset): Private provenance binding keys. Current source authority is checked before
                serving; keys are never published.
    """

    path: str
    title: str
    description: str
    kind: NetworkPageKind
    access: NetworkAccess
    sources: list[str]
    markdown: str | Unset = UNSET
    handler: str | Unset = UNSET
    cache_seconds: int | Unset = 0
    stale_seconds: int | Unset = 0
    observed_at: datetime.datetime | Unset = UNSET
    source_bindings: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        path = self.path

        title = self.title

        description = self.description

        kind = self.kind.value

        access = self.access.to_dict()

        sources = self.sources

        markdown = self.markdown

        handler = self.handler

        cache_seconds = self.cache_seconds

        stale_seconds = self.stale_seconds

        observed_at: str | Unset = UNSET
        if not isinstance(self.observed_at, Unset):
            observed_at = self.observed_at.isoformat()

        source_bindings: list[str] | Unset = UNSET
        if not isinstance(self.source_bindings, Unset):
            source_bindings = self.source_bindings

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "path": path,
                "title": title,
                "description": description,
                "kind": kind,
                "access": access,
                "sources": sources,
            }
        )
        if markdown is not UNSET:
            field_dict["markdown"] = markdown
        if handler is not UNSET:
            field_dict["handler"] = handler
        if cache_seconds is not UNSET:
            field_dict["cache_seconds"] = cache_seconds
        if stale_seconds is not UNSET:
            field_dict["stale_seconds"] = stale_seconds
        if observed_at is not UNSET:
            field_dict["observed_at"] = observed_at
        if source_bindings is not UNSET:
            field_dict["source_bindings"] = source_bindings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.network_access import NetworkAccess  # noqa: PLC0415

        d = dict(src_dict)
        path = d.pop("path")

        title = d.pop("title")

        description = d.pop("description")

        kind = NetworkPageKind(d.pop("kind"))

        access = NetworkAccess.from_dict(d.pop("access"))

        sources = cast(list[str], d.pop("sources"))

        markdown = d.pop("markdown", UNSET)

        handler = d.pop("handler", UNSET)

        cache_seconds = d.pop("cache_seconds", UNSET)

        stale_seconds = d.pop("stale_seconds", UNSET)

        _observed_at = d.pop("observed_at", UNSET)
        observed_at: datetime.datetime | Unset
        if isinstance(_observed_at, Unset):
            observed_at = UNSET
        else:
            observed_at = datetime.datetime.fromisoformat(_observed_at)

        source_bindings = cast(list[str], d.pop("source_bindings", UNSET))

        network_page = cls(
            path=path,
            title=title,
            description=description,
            kind=kind,
            access=access,
            sources=sources,
            markdown=markdown,
            handler=handler,
            cache_seconds=cache_seconds,
            stale_seconds=stale_seconds,
            observed_at=observed_at,
            source_bindings=source_bindings,
        )

        return network_page
