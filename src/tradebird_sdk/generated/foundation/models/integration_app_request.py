from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="IntegrationAppRequest")


@_attrs_define
class IntegrationAppRequest:
    """
    Attributes:
        connector (str):
    """

    connector: str

    def to_dict(self) -> dict[str, Any]:
        connector = self.connector

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "connector": connector,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        connector = d.pop("connector")

        integration_app_request = cls(
            connector=connector,
        )

        return integration_app_request
