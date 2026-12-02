from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.supplier_connection_object import SupplierConnectionObject
from ..models.supplier_connection_side import SupplierConnectionSide
from ..models.supplier_connection_status import SupplierConnectionStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="SupplierConnection")


@_attrs_define
class SupplierConnection:
    """
    Attributes:
        object_ (SupplierConnectionObject):
        id (UUID):
        buyer_tenant_id (UUID):
        seller_tenant_id (UUID):
        status (SupplierConnectionStatus):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        invitation_id (UUID | Unset):
        buyer_context (str | Unset):
        seller_context (str | Unset):
        counterpart_name (str | Unset): The other org's name (resolved based on caller's side).
        side (SupplierConnectionSide | Unset): Which side the current tenant is on in this connection.
    """

    object_: SupplierConnectionObject
    id: UUID
    buyer_tenant_id: UUID
    seller_tenant_id: UUID
    status: SupplierConnectionStatus
    created_at: datetime.datetime
    updated_at: datetime.datetime
    invitation_id: UUID | Unset = UNSET
    buyer_context: str | Unset = UNSET
    seller_context: str | Unset = UNSET
    counterpart_name: str | Unset = UNSET
    side: SupplierConnectionSide | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        buyer_tenant_id = str(self.buyer_tenant_id)

        seller_tenant_id = str(self.seller_tenant_id)

        status = self.status.value

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        invitation_id: str | Unset = UNSET
        if not isinstance(self.invitation_id, Unset):
            invitation_id = str(self.invitation_id)

        buyer_context = self.buyer_context

        seller_context = self.seller_context

        counterpart_name = self.counterpart_name

        side: str | Unset = UNSET
        if not isinstance(self.side, Unset):
            side = self.side.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "buyer_tenant_id": buyer_tenant_id,
                "seller_tenant_id": seller_tenant_id,
                "status": status,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if invitation_id is not UNSET:
            field_dict["invitation_id"] = invitation_id
        if buyer_context is not UNSET:
            field_dict["buyer_context"] = buyer_context
        if seller_context is not UNSET:
            field_dict["seller_context"] = seller_context
        if counterpart_name is not UNSET:
            field_dict["counterpart_name"] = counterpart_name
        if side is not UNSET:
            field_dict["side"] = side

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = SupplierConnectionObject(d.pop("object"))

        id = UUID(d.pop("id"))

        buyer_tenant_id = UUID(d.pop("buyer_tenant_id"))

        seller_tenant_id = UUID(d.pop("seller_tenant_id"))

        status = SupplierConnectionStatus(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        _invitation_id = d.pop("invitation_id", UNSET)
        invitation_id: UUID | Unset
        if isinstance(_invitation_id, Unset):
            invitation_id = UNSET
        else:
            invitation_id = UUID(_invitation_id)

        buyer_context = d.pop("buyer_context", UNSET)

        seller_context = d.pop("seller_context", UNSET)

        counterpart_name = d.pop("counterpart_name", UNSET)

        _side = d.pop("side", UNSET)
        side: SupplierConnectionSide | Unset
        if isinstance(_side, Unset):
            side = UNSET
        else:
            side = SupplierConnectionSide(_side)

        supplier_connection = cls(
            object_=object_,
            id=id,
            buyer_tenant_id=buyer_tenant_id,
            seller_tenant_id=seller_tenant_id,
            status=status,
            created_at=created_at,
            updated_at=updated_at,
            invitation_id=invitation_id,
            buyer_context=buyer_context,
            seller_context=seller_context,
            counterpart_name=counterpart_name,
            side=side,
        )

        supplier_connection.additional_properties = d
        return supplier_connection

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
