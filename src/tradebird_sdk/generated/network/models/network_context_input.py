from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="NetworkContextInput")


@_attrs_define
class NetworkContextInput:
    """
    Attributes:
        company_slug (str):
    """

    company_slug: str

    def to_dict(self) -> dict[str, Any]:
        company_slug = self.company_slug

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "company_slug": company_slug,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        company_slug = d.pop("company_slug")

        network_context_input = cls(
            company_slug=company_slug,
        )

        return network_context_input
