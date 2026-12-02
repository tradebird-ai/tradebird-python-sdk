from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="NetworkSharingRule")


@_attrs_define
class NetworkSharingRule:
    """One company-approved qualification rule reused by material and tools. Revision is the SHA256 of normalized criteria;
    display-title changes do not invalidate decisions.

        Attributes:
            key (str):
            title (str):
            criteria (str):
            revision (str):
    """

    key: str
    title: str
    criteria: str
    revision: str

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        title = self.title

        criteria = self.criteria

        revision = self.revision

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "title": title,
                "criteria": criteria,
                "revision": revision,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key")

        title = d.pop("title")

        criteria = d.pop("criteria")

        revision = d.pop("revision")

        network_sharing_rule = cls(
            key=key,
            title=title,
            criteria=criteria,
            revision=revision,
        )

        return network_sharing_rule
