from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.shared_trade_session_object import SharedTradeSessionObject

T = TypeVar("T", bound="SharedTradeSession")


@_attrs_define
class SharedTradeSession:
    """
    Attributes:
        object_ (SharedTradeSessionObject):
        id (UUID):
        buyer_tenant_id (UUID):
        seller_tenant_id (None | UUID):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
    """

    object_: SharedTradeSessionObject
    id: UUID
    buyer_tenant_id: UUID
    seller_tenant_id: None | UUID
    created_at: datetime.datetime
    updated_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        buyer_tenant_id = str(self.buyer_tenant_id)

        seller_tenant_id: None | str
        if isinstance(self.seller_tenant_id, UUID):
            seller_tenant_id = str(self.seller_tenant_id)
        else:
            seller_tenant_id = self.seller_tenant_id

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "object": object_,
                "id": id,
                "buyer_tenant_id": buyer_tenant_id,
                "seller_tenant_id": seller_tenant_id,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = SharedTradeSessionObject(d.pop("object"))

        id = UUID(d.pop("id"))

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

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        shared_trade_session = cls(
            object_=object_,
            id=id,
            buyer_tenant_id=buyer_tenant_id,
            seller_tenant_id=seller_tenant_id,
            created_at=created_at,
            updated_at=updated_at,
        )

        return shared_trade_session
