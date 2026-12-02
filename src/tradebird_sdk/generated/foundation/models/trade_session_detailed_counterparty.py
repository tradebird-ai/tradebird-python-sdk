from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.invitation_status import InvitationStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="TradeSessionDetailedCounterparty")


@_attrs_define
class TradeSessionDetailedCounterparty:
    """
    Attributes:
        name (str):
        tenant_id (None | Unset | UUID):
        email (None | str | Unset):
        invitation_status (InvitationStatus | Unset):
        invitation_accept_url (None | str | Unset):
    """

    name: str
    tenant_id: None | Unset | UUID = UNSET
    email: None | str | Unset = UNSET
    invitation_status: InvitationStatus | Unset = UNSET
    invitation_accept_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        tenant_id: None | str | Unset
        if isinstance(self.tenant_id, Unset):
            tenant_id = UNSET
        elif isinstance(self.tenant_id, UUID):
            tenant_id = str(self.tenant_id)
        else:
            tenant_id = self.tenant_id

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        invitation_status: str | Unset = UNSET
        if not isinstance(self.invitation_status, Unset):
            invitation_status = self.invitation_status.value

        invitation_accept_url: None | str | Unset
        if isinstance(self.invitation_accept_url, Unset):
            invitation_accept_url = UNSET
        else:
            invitation_accept_url = self.invitation_accept_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if tenant_id is not UNSET:
            field_dict["tenant_id"] = tenant_id
        if email is not UNSET:
            field_dict["email"] = email
        if invitation_status is not UNSET:
            field_dict["invitation_status"] = invitation_status
        if invitation_accept_url is not UNSET:
            field_dict["invitation_accept_url"] = invitation_accept_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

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

        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))

        _invitation_status = d.pop("invitation_status", UNSET)
        invitation_status: InvitationStatus | Unset
        if isinstance(_invitation_status, Unset):
            invitation_status = UNSET
        else:
            invitation_status = InvitationStatus(_invitation_status)

        def _parse_invitation_accept_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invitation_accept_url = _parse_invitation_accept_url(d.pop("invitation_accept_url", UNSET))

        trade_session_detailed_counterparty = cls(
            name=name,
            tenant_id=tenant_id,
            email=email,
            invitation_status=invitation_status,
            invitation_accept_url=invitation_accept_url,
        )

        trade_session_detailed_counterparty.additional_properties = d
        return trade_session_detailed_counterparty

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
