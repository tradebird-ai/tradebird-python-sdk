from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="WebhookTestData")


@_attrs_define
class WebhookTestData:
    """
    Attributes:
        synthetic (bool):
    """

    synthetic: bool

    def to_dict(self) -> dict[str, Any]:
        synthetic = self.synthetic

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "synthetic": synthetic,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        synthetic = d.pop("synthetic")

        webhook_test_data = cls(
            synthetic=synthetic,
        )

        return webhook_test_data
