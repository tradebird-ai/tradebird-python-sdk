from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="NetworkBuyerMaterialInput")


@_attrs_define
class NetworkBuyerMaterialInput:
    """
    Attributes:
        company_slug (str):
        path (str):
        conversation_id (UUID):
    """

    company_slug: str
    path: str
    conversation_id: UUID

    def to_dict(self) -> dict[str, Any]:
        company_slug = self.company_slug

        path = self.path

        conversation_id = str(self.conversation_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "company_slug": company_slug,
                "path": path,
                "conversation_id": conversation_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        company_slug = d.pop("company_slug")

        path = d.pop("path")

        conversation_id = UUID(d.pop("conversation_id"))

        network_buyer_material_input = cls(
            company_slug=company_slug,
            path=path,
            conversation_id=conversation_id,
        )

        return network_buyer_material_input
