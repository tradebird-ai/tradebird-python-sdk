from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.trade_session_object import TradeSessionObject
from ..types import UNSET, Unset

T = TypeVar("T", bound="TradeSession")


@_attrs_define
class TradeSession:
    """
    Attributes:
        object_ (TradeSessionObject):
        id (UUID):
        buying_space_id (UUID):
        buyer_tenant_id (UUID):
        seller_tenant_id (None | UUID):
        connection_id (None | UUID):
        invitation_id (None | UUID):
        created_by (UUID):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        archived_at (datetime.datetime | None | Unset):
        unread_count (int | Unset):
    """

    object_: TradeSessionObject
    id: UUID
    buying_space_id: UUID
    buyer_tenant_id: UUID
    seller_tenant_id: None | UUID
    connection_id: None | UUID
    invitation_id: None | UUID
    created_by: UUID
    created_at: datetime.datetime
    updated_at: datetime.datetime
    archived_at: datetime.datetime | None | Unset = UNSET
    unread_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        buying_space_id = str(self.buying_space_id)

        buyer_tenant_id = str(self.buyer_tenant_id)

        seller_tenant_id: None | str
        if isinstance(self.seller_tenant_id, UUID):
            seller_tenant_id = str(self.seller_tenant_id)
        else:
            seller_tenant_id = self.seller_tenant_id

        connection_id: None | str
        if isinstance(self.connection_id, UUID):
            connection_id = str(self.connection_id)
        else:
            connection_id = self.connection_id

        invitation_id: None | str
        if isinstance(self.invitation_id, UUID):
            invitation_id = str(self.invitation_id)
        else:
            invitation_id = self.invitation_id

        created_by = str(self.created_by)

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        archived_at: None | str | Unset
        if isinstance(self.archived_at, Unset):
            archived_at = UNSET
        elif isinstance(self.archived_at, datetime.datetime):
            archived_at = self.archived_at.isoformat()
        else:
            archived_at = self.archived_at

        unread_count = self.unread_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "buying_space_id": buying_space_id,
                "buyer_tenant_id": buyer_tenant_id,
                "seller_tenant_id": seller_tenant_id,
                "connection_id": connection_id,
                "invitation_id": invitation_id,
                "created_by": created_by,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if archived_at is not UNSET:
            field_dict["archived_at"] = archived_at
        if unread_count is not UNSET:
            field_dict["unread_count"] = unread_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = TradeSessionObject(d.pop("object"))

        id = UUID(d.pop("id"))

        buying_space_id = UUID(d.pop("buying_space_id"))

        buyer_tenant_id = UUID(d.pop("buyer_tenant_id"))

        def _parse_seller_tenant_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                seller_tenant_id_type_0 = UUID(data)

                return seller_tenant_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        seller_tenant_id = _parse_seller_tenant_id(d.pop("seller_tenant_id"))

        def _parse_connection_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                connection_id_type_0 = UUID(data)

                return connection_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        connection_id = _parse_connection_id(d.pop("connection_id"))

        def _parse_invitation_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                invitation_id_type_0 = UUID(data)

                return invitation_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        invitation_id = _parse_invitation_id(d.pop("invitation_id"))

        created_by = UUID(d.pop("created_by"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_archived_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                archived_at_type_0 = datetime.datetime.fromisoformat(data)

                return archived_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        archived_at = _parse_archived_at(d.pop("archived_at", UNSET))

        unread_count = d.pop("unread_count", UNSET)

        trade_session = cls(
            object_=object_,
            id=id,
            buying_space_id=buying_space_id,
            buyer_tenant_id=buyer_tenant_id,
            seller_tenant_id=seller_tenant_id,
            connection_id=connection_id,
            invitation_id=invitation_id,
            created_by=created_by,
            created_at=created_at,
            updated_at=updated_at,
            archived_at=archived_at,
            unread_count=unread_count,
        )

        trade_session.additional_properties = d
        return trade_session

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
