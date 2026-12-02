from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.buying_space_outreach_batch_object import BuyingSpaceOutreachBatchObject
from ..models.buying_space_outreach_purpose import BuyingSpaceOutreachPurpose
from ..models.buying_space_outreach_status import BuyingSpaceOutreachStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.buying_space_outreach_seller import BuyingSpaceOutreachSeller


T = TypeVar("T", bound="BuyingSpaceOutreachBatch")


@_attrs_define
class BuyingSpaceOutreachBatch:
    """
    Attributes:
        object_ (BuyingSpaceOutreachBatchObject):
        id (UUID):
        buying_space_id (UUID):
        purpose (BuyingSpaceOutreachPurpose):
        revision (int):
        status (BuyingSpaceOutreachStatus):
        approved_message (str):
        shared_context_summary (str):
        followups_allowed (bool):
        sellers (list[BuyingSpaceOutreachSeller]):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        conversation_id (None | Unset | UUID):
        parent_run_id (None | Unset | UUID):
        private_summary (str | Unset):
        approved_at (datetime.datetime | None | Unset):
        completed_at (datetime.datetime | None | Unset):
    """

    object_: BuyingSpaceOutreachBatchObject
    id: UUID
    buying_space_id: UUID
    purpose: BuyingSpaceOutreachPurpose
    revision: int
    status: BuyingSpaceOutreachStatus
    approved_message: str
    shared_context_summary: str
    followups_allowed: bool
    sellers: list[BuyingSpaceOutreachSeller]
    created_at: datetime.datetime
    updated_at: datetime.datetime
    conversation_id: None | Unset | UUID = UNSET
    parent_run_id: None | Unset | UUID = UNSET
    private_summary: str | Unset = UNSET
    approved_at: datetime.datetime | None | Unset = UNSET
    completed_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        buying_space_id = str(self.buying_space_id)

        purpose = self.purpose.value

        revision = self.revision

        status = self.status.value

        approved_message = self.approved_message

        shared_context_summary = self.shared_context_summary

        followups_allowed = self.followups_allowed

        sellers = []
        for sellers_item_data in self.sellers:
            sellers_item = sellers_item_data.to_dict()
            sellers.append(sellers_item)

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        conversation_id: None | str | Unset
        if isinstance(self.conversation_id, Unset):
            conversation_id = UNSET
        elif isinstance(self.conversation_id, UUID):
            conversation_id = str(self.conversation_id)
        else:
            conversation_id = self.conversation_id

        parent_run_id: None | str | Unset
        if isinstance(self.parent_run_id, Unset):
            parent_run_id = UNSET
        elif isinstance(self.parent_run_id, UUID):
            parent_run_id = str(self.parent_run_id)
        else:
            parent_run_id = self.parent_run_id

        private_summary = self.private_summary

        approved_at: None | str | Unset
        if isinstance(self.approved_at, Unset):
            approved_at = UNSET
        elif isinstance(self.approved_at, datetime.datetime):
            approved_at = self.approved_at.isoformat()
        else:
            approved_at = self.approved_at

        completed_at: None | str | Unset
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "buying_space_id": buying_space_id,
                "purpose": purpose,
                "revision": revision,
                "status": status,
                "approved_message": approved_message,
                "shared_context_summary": shared_context_summary,
                "followups_allowed": followups_allowed,
                "sellers": sellers,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if conversation_id is not UNSET:
            field_dict["conversation_id"] = conversation_id
        if parent_run_id is not UNSET:
            field_dict["parent_run_id"] = parent_run_id
        if private_summary is not UNSET:
            field_dict["private_summary"] = private_summary
        if approved_at is not UNSET:
            field_dict["approved_at"] = approved_at
        if completed_at is not UNSET:
            field_dict["completed_at"] = completed_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.buying_space_outreach_seller import BuyingSpaceOutreachSeller  # noqa: PLC0415

        d = dict(src_dict)
        object_ = BuyingSpaceOutreachBatchObject(d.pop("object"))

        id = UUID(d.pop("id"))

        buying_space_id = UUID(d.pop("buying_space_id"))

        purpose = BuyingSpaceOutreachPurpose(d.pop("purpose"))

        revision = d.pop("revision")

        status = BuyingSpaceOutreachStatus(d.pop("status"))

        approved_message = d.pop("approved_message")

        shared_context_summary = d.pop("shared_context_summary")

        followups_allowed = d.pop("followups_allowed")

        sellers = []
        _sellers = d.pop("sellers")
        for sellers_item_data in _sellers:
            sellers_item = BuyingSpaceOutreachSeller.from_dict(sellers_item_data)

            sellers.append(sellers_item)

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_conversation_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                conversation_id_type_0 = UUID(data)

                return conversation_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        conversation_id = _parse_conversation_id(d.pop("conversation_id", UNSET))

        def _parse_parent_run_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                parent_run_id_type_0 = UUID(data)

                return parent_run_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        parent_run_id = _parse_parent_run_id(d.pop("parent_run_id", UNSET))

        private_summary = d.pop("private_summary", UNSET)

        def _parse_approved_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                approved_at_type_0 = datetime.datetime.fromisoformat(data)

                return approved_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        approved_at = _parse_approved_at(d.pop("approved_at", UNSET))

        def _parse_completed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)

                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        completed_at = _parse_completed_at(d.pop("completed_at", UNSET))

        buying_space_outreach_batch = cls(
            object_=object_,
            id=id,
            buying_space_id=buying_space_id,
            purpose=purpose,
            revision=revision,
            status=status,
            approved_message=approved_message,
            shared_context_summary=shared_context_summary,
            followups_allowed=followups_allowed,
            sellers=sellers,
            created_at=created_at,
            updated_at=updated_at,
            conversation_id=conversation_id,
            parent_run_id=parent_run_id,
            private_summary=private_summary,
            approved_at=approved_at,
            completed_at=completed_at,
        )

        buying_space_outreach_batch.additional_properties = d
        return buying_space_outreach_batch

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
