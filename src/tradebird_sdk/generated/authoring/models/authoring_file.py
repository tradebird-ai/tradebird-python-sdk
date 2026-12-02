from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.authoring_file_encoding import AuthoringFileEncoding
from ..types import UNSET, Unset

T = TypeVar("T", bound="AuthoringFile")


@_attrs_define
class AuthoringFile:
    """
    Attributes:
        path (str):
        content (str):
        encoding (AuthoringFileEncoding):
        executable (bool | Unset):  Default: False.
    """

    path: str
    content: str
    encoding: AuthoringFileEncoding
    executable: bool | Unset = False

    def to_dict(self) -> dict[str, Any]:
        path = self.path

        content = self.content

        encoding = self.encoding.value

        executable = self.executable

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "path": path,
                "content": content,
                "encoding": encoding,
            }
        )
        if executable is not UNSET:
            field_dict["executable"] = executable

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        path = d.pop("path")

        content = d.pop("content")

        encoding = AuthoringFileEncoding(d.pop("encoding"))

        executable = d.pop("executable", UNSET)

        authoring_file = cls(
            path=path,
            content=content,
            encoding=encoding,
            executable=executable,
        )

        return authoring_file
