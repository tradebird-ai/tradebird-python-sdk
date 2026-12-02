from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.received_knowledge_share_object import ReceivedKnowledgeShareObject
from ..types import UNSET, Unset

T = TypeVar("T", bound="ReceivedKnowledgeShare")


@_attrs_define
class ReceivedKnowledgeShare:
    """
    Attributes:
        object_ (ReceivedKnowledgeShareObject):
        id (UUID):
        owner_tenant_id (UUID):
        recipient_tenant_id (UUID):
        knowledge_id (UUID):
        knowledge_version_id (UUID):
        shared_by_user_id (UUID):
        shared_at (datetime.datetime):
        trade_session_id (None | Unset | UUID):
        approval_id (None | Unset | UUID):
        superseded_by_share_id (None | Unset | UUID):
        revoked_at (datetime.datetime | None | Unset):
    """

    object_: ReceivedKnowledgeShareObject
    id: UUID
    owner_tenant_id: UUID
    recipient_tenant_id: UUID
    knowledge_id: UUID
    knowledge_version_id: UUID
    shared_by_user_id: UUID
    shared_at: datetime.datetime
    trade_session_id: None | Unset | UUID = UNSET
    approval_id: None | Unset | UUID = UNSET
    superseded_by_share_id: None | Unset | UUID = UNSET
    revoked_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        owner_tenant_id = str(self.owner_tenant_id)

        recipient_tenant_id = str(self.recipient_tenant_id)

        knowledge_id = str(self.knowledge_id)

        knowledge_version_id = str(self.knowledge_version_id)

        shared_by_user_id = str(self.shared_by_user_id)

        shared_at = self.shared_at.isoformat()

        trade_session_id: None | str | Unset
        if isinstance(self.trade_session_id, Unset):
            trade_session_id = UNSET
        elif isinstance(self.trade_session_id, UUID):
            trade_session_id = str(self.trade_session_id)
        else:
            trade_session_id = self.trade_session_id

        approval_id: None | str | Unset
        if isinstance(self.approval_id, Unset):
            approval_id = UNSET
        elif isinstance(self.approval_id, UUID):
            approval_id = str(self.approval_id)
        else:
            approval_id = self.approval_id

        superseded_by_share_id: None | str | Unset
        if isinstance(self.superseded_by_share_id, Unset):
            superseded_by_share_id = UNSET
        elif isinstance(self.superseded_by_share_id, UUID):
            superseded_by_share_id = str(self.superseded_by_share_id)
        else:
            superseded_by_share_id = self.superseded_by_share_id

        revoked_at: None | str | Unset
        if isinstance(self.revoked_at, Unset):
            revoked_at = UNSET
        elif isinstance(self.revoked_at, datetime.datetime):
            revoked_at = self.revoked_at.isoformat()
        else:
            revoked_at = self.revoked_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "owner_tenant_id": owner_tenant_id,
                "recipient_tenant_id": recipient_tenant_id,
                "knowledge_id": knowledge_id,
                "knowledge_version_id": knowledge_version_id,
                "shared_by_user_id": shared_by_user_id,
                "shared_at": shared_at,
            }
        )
        if trade_session_id is not UNSET:
            field_dict["trade_session_id"] = trade_session_id
        if approval_id is not UNSET:
            field_dict["approval_id"] = approval_id
        if superseded_by_share_id is not UNSET:
            field_dict["superseded_by_share_id"] = superseded_by_share_id
        if revoked_at is not UNSET:
            field_dict["revoked_at"] = revoked_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = ReceivedKnowledgeShareObject(d.pop("object"))

        id = UUID(d.pop("id"))

        owner_tenant_id = UUID(d.pop("owner_tenant_id"))

        recipient_tenant_id = UUID(d.pop("recipient_tenant_id"))

        knowledge_id = UUID(d.pop("knowledge_id"))

        knowledge_version_id = UUID(d.pop("knowledge_version_id"))

        shared_by_user_id = UUID(d.pop("shared_by_user_id"))

        shared_at = datetime.datetime.fromisoformat(d.pop("shared_at"))

        def _parse_trade_session_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trade_session_id_type_0 = UUID(data)

                return trade_session_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        trade_session_id = _parse_trade_session_id(d.pop("trade_session_id", UNSET))

        def _parse_approval_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                approval_id_type_0 = UUID(data)

                return approval_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        approval_id = _parse_approval_id(d.pop("approval_id", UNSET))

        def _parse_superseded_by_share_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                superseded_by_share_id_type_0 = UUID(data)

                return superseded_by_share_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        superseded_by_share_id = _parse_superseded_by_share_id(
            d.pop("superseded_by_share_id", UNSET)
        )

        def _parse_revoked_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                revoked_at_type_0 = datetime.datetime.fromisoformat(data)

                return revoked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        revoked_at = _parse_revoked_at(d.pop("revoked_at", UNSET))

        received_knowledge_share = cls(
            object_=object_,
            id=id,
            owner_tenant_id=owner_tenant_id,
            recipient_tenant_id=recipient_tenant_id,
            knowledge_id=knowledge_id,
            knowledge_version_id=knowledge_version_id,
            shared_by_user_id=shared_by_user_id,
            shared_at=shared_at,
            trade_session_id=trade_session_id,
            approval_id=approval_id,
            superseded_by_share_id=superseded_by_share_id,
            revoked_at=revoked_at,
        )

        received_knowledge_share.additional_properties = d
        return received_knowledge_share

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
