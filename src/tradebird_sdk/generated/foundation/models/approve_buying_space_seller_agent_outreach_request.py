from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.approve_buying_space_seller_agent_outreach_seller import (
        ApproveBuyingSpaceSellerAgentOutreachSeller,
    )


T = TypeVar("T", bound="ApproveBuyingSpaceSellerAgentOutreachRequest")


@_attrs_define
class ApproveBuyingSpaceSellerAgentOutreachRequest:
    """
    Attributes:
        batch_id (UUID):
        expected_revision (int):
        sellers (list[ApproveBuyingSpaceSellerAgentOutreachSeller]):
        shared_context_summary (str):
        followups_allowed (bool | Unset):  Default: True.
    """

    batch_id: UUID
    expected_revision: int
    sellers: list[ApproveBuyingSpaceSellerAgentOutreachSeller]
    shared_context_summary: str
    followups_allowed: bool | Unset = True
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        batch_id = str(self.batch_id)

        expected_revision = self.expected_revision

        sellers = []
        for sellers_item_data in self.sellers:
            sellers_item = sellers_item_data.to_dict()
            sellers.append(sellers_item)

        shared_context_summary = self.shared_context_summary

        followups_allowed = self.followups_allowed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "batch_id": batch_id,
                "expected_revision": expected_revision,
                "sellers": sellers,
                "shared_context_summary": shared_context_summary,
            }
        )
        if followups_allowed is not UNSET:
            field_dict["followups_allowed"] = followups_allowed

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.approve_buying_space_seller_agent_outreach_seller import (
            ApproveBuyingSpaceSellerAgentOutreachSeller,  # noqa: PLC0415
        )

        d = dict(src_dict)
        batch_id = UUID(d.pop("batch_id"))

        expected_revision = d.pop("expected_revision")

        sellers = []
        _sellers = d.pop("sellers")
        for sellers_item_data in _sellers:
            sellers_item = ApproveBuyingSpaceSellerAgentOutreachSeller.from_dict(sellers_item_data)

            sellers.append(sellers_item)

        shared_context_summary = d.pop("shared_context_summary")

        followups_allowed = d.pop("followups_allowed", UNSET)

        approve_buying_space_seller_agent_outreach_request = cls(
            batch_id=batch_id,
            expected_revision=expected_revision,
            sellers=sellers,
            shared_context_summary=shared_context_summary,
            followups_allowed=followups_allowed,
        )

        approve_buying_space_seller_agent_outreach_request.additional_properties = d
        return approve_buying_space_seller_agent_outreach_request

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
