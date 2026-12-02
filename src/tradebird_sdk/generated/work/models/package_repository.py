from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="PackageRepository")


@_attrs_define
class PackageRepository:
    """
    Attributes:
        index_url (str):
        hosts (list[str]):
    """

    index_url: str
    hosts: list[str]

    def to_dict(self) -> dict[str, Any]:
        index_url = self.index_url

        hosts = self.hosts

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "index_url": index_url,
                "hosts": hosts,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        index_url = d.pop("index_url")

        hosts = cast(list[str], d.pop("hosts"))

        package_repository = cls(
            index_url=index_url,
            hosts=hosts,
        )

        return package_repository
