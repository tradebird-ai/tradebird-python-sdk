from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="AuthoringFileEntry")


@_attrs_define
class AuthoringFileEntry:
    """
    Attributes:
        path (str):
        size_bytes (int):
        executable (bool):
    """

    path: str
    size_bytes: int
    executable: bool

    def to_dict(self) -> dict[str, Any]:
        path = self.path

        size_bytes = self.size_bytes

        executable = self.executable

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "path": path,
                "size_bytes": size_bytes,
                "executable": executable,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        path = d.pop("path")

        size_bytes = d.pop("size_bytes")

        executable = d.pop("executable")

        authoring_file_entry = cls(
            path=path,
            size_bytes=size_bytes,
            executable=executable,
        )

        return authoring_file_entry
