from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.invitation_kind import InvitationKind
from ..models.supplier_invitation_acceptance_result_object import (
    SupplierInvitationAcceptanceResultObject,
)
from ..models.supplier_invitation_acceptance_result_status import (
    SupplierInvitationAcceptanceResultStatus,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SupplierInvitationAcceptanceResult")


@_attrs_define
class SupplierInvitationAcceptanceResult:
    """Result returned after accepting an invitation.

    Attributes:
        object_ (SupplierInvitationAcceptanceResultObject):
        status (SupplierInvitationAcceptanceResultStatus):
        kind (InvitationKind):
        tenant_id (None | Unset | UUID): Tenant joined by a tenant member invitation.
        connection_id (None | Unset | UUID):
        trade_session_id (None | Unset | UUID): Trade Session created or found for this invite, when the invite belongs
            to a Buying Space seller.
        redirect_to (None | str | Unset):  Example: /sessions/00000000-0000-0000-0000-000000000000.
    """

    object_: SupplierInvitationAcceptanceResultObject
    status: SupplierInvitationAcceptanceResultStatus
    kind: InvitationKind
    tenant_id: None | Unset | UUID = UNSET
    connection_id: None | Unset | UUID = UNSET
    trade_session_id: None | Unset | UUID = UNSET
    redirect_to: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        status = self.status.value

        kind = self.kind.value

        tenant_id: None | str | Unset
        if isinstance(self.tenant_id, Unset):
            tenant_id = UNSET
        elif isinstance(self.tenant_id, UUID):
            tenant_id = str(self.tenant_id)
        else:
            tenant_id = self.tenant_id

        connection_id: None | str | Unset
        if isinstance(self.connection_id, Unset):
            connection_id = UNSET
        elif isinstance(self.connection_id, UUID):
            connection_id = str(self.connection_id)
        else:
            connection_id = self.connection_id

        trade_session_id: None | str | Unset
        if isinstance(self.trade_session_id, Unset):
            trade_session_id = UNSET
        elif isinstance(self.trade_session_id, UUID):
            trade_session_id = str(self.trade_session_id)
        else:
            trade_session_id = self.trade_session_id

        redirect_to: None | str | Unset
        if isinstance(self.redirect_to, Unset):
            redirect_to = UNSET
        else:
            redirect_to = self.redirect_to

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "status": status,
                "kind": kind,
            }
        )
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if connection_id is not UNSET:
            field_dict["connection_id"] = connection_id
        if trade_session_id is not UNSET:
            field_dict["trade_session_id"] = trade_session_id
        if redirect_to is not UNSET:
            field_dict["redirect_to"] = redirect_to

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = SupplierInvitationAcceptanceResultObject(d.pop("object"))

        status = SupplierInvitationAcceptanceResultStatus(d.pop("status"))

        kind = InvitationKind(d.pop("kind"))

        def _parse_tenant_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                tenant_id_type_0 = UUID(data)

                return tenant_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        tenant_id = _parse_tenant_id(d.pop("tenant_id", UNSET))

        def _parse_connection_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                connection_id_type_0 = UUID(data)

                return connection_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        connection_id = _parse_connection_id(d.pop("connection_id", UNSET))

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

        def _parse_redirect_to(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        redirect_to = _parse_redirect_to(d.pop("redirect_to", UNSET))

        supplier_invitation_acceptance_result = cls(
            object_=object_,
            status=status,
            kind=kind,
            tenant_id=tenant_id,
            connection_id=connection_id,
            trade_session_id=trade_session_id,
            redirect_to=redirect_to,
        )

        supplier_invitation_acceptance_result.additional_properties = d
        return supplier_invitation_acceptance_result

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
