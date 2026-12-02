from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.network_media_content_type import NetworkMediaContentType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.network_access import NetworkAccess


T = TypeVar("T", bound="NetworkMedia")


@_attrs_define
class NetworkMedia:
    """Explicit reviewed media export, at most 2 MiB decoded per file. Packaging validates bytes and paths. Protected bytes
    never enter a public asset store or cache.

        Attributes:
            path (str):
            content_type (NetworkMediaContentType):
            sha256 (str):
            data (str):
            access (NetworkAccess): Per-item buyer requirements in addition to current resource permissions. Qualified
                access requires a rule. Approved access requires an exact human grant and may also require a qualification rule.
                Caller claims never supply authority.
            source_bindings (list[str] | Unset): Private provenance; source withdrawal prevents serving this export.
    """

    path: str
    content_type: NetworkMediaContentType
    sha256: str
    data: str
    access: NetworkAccess
    source_bindings: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        path = self.path

        content_type = self.content_type.value

        sha256 = self.sha256

        data = self.data

        access = self.access.to_dict()

        source_bindings: list[str] | Unset = UNSET
        if not isinstance(self.source_bindings, Unset):
            source_bindings = self.source_bindings

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "path": path,
                "content_type": content_type,
                "sha256": sha256,
                "data": data,
                "access": access,
            }
        )
        if source_bindings is not UNSET:
            field_dict["source_bindings"] = source_bindings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.network_access import NetworkAccess  # noqa: PLC0415

        d = dict(src_dict)
        path = d.pop("path")

        content_type = NetworkMediaContentType(d.pop("content_type"))

        sha256 = d.pop("sha256")

        data = d.pop("data")

        access = NetworkAccess.from_dict(d.pop("access"))

        source_bindings = cast(list[str], d.pop("source_bindings", UNSET))

        network_media = cls(
            path=path,
            content_type=content_type,
            sha256=sha256,
            data=data,
            access=access,
            source_bindings=source_bindings,
        )

        return network_media
