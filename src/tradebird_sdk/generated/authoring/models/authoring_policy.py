from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="AuthoringPolicy")


@_attrs_define
class AuthoringPolicy:
    """
    Attributes:
        online (bool):
        hosts (list[str]):
    """

    online: bool
    hosts: list[str]

    def to_dict(self) -> dict[str, Any]:
        online = self.online

        hosts = self.hosts

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "online": online,
                "hosts": hosts,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        online = d.pop("online")

        hosts = cast(list[str], d.pop("hosts"))

        authoring_policy = cls(
            online=online,
            hosts=hosts,
        )

        return authoring_policy
