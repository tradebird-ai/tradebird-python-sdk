from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.invitation_email_delivery_status import InvitationEmailDeliveryStatus
from ..models.invitation_status import InvitationStatus
from ..models.tenant_member_invitation_object import TenantMemberInvitationObject
from ..models.tenant_member_invitation_role import TenantMemberInvitationRole
from ..types import UNSET, Unset

T = TypeVar("T", bound="TenantMemberInvitation")


@_attrs_define
class TenantMemberInvitation:
    """
    Attributes:
        object_ (TenantMemberInvitationObject):
        id (UUID):
        email (str):
        role (TenantMemberInvitationRole):
        status (InvitationStatus):
        email_delivery_status (InvitationEmailDeliveryStatus): Email submission and delivery outcome. Sent means
            submitted to the provider; delivered means accepted by the recipient server. Failed includes bounce,
            suppression, complaint, and send failure.
        expires_at (datetime.datetime):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        invitation_accept_url (None | str | Unset): Shareable acceptance URL. Raw invite tokens are not exposed
            separately.
        email_sent_at (datetime.datetime | None | Unset):
    """

    object_: TenantMemberInvitationObject
    id: UUID
    email: str
    role: TenantMemberInvitationRole
    status: InvitationStatus
    email_delivery_status: InvitationEmailDeliveryStatus
    expires_at: datetime.datetime
    created_at: datetime.datetime
    updated_at: datetime.datetime
    invitation_accept_url: None | str | Unset = UNSET
    email_sent_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        email = self.email

        role = self.role.value

        status = self.status.value

        email_delivery_status = self.email_delivery_status.value

        expires_at = self.expires_at.isoformat()

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        invitation_accept_url: None | str | Unset
        if isinstance(self.invitation_accept_url, Unset):
            invitation_accept_url = UNSET
        else:
            invitation_accept_url = self.invitation_accept_url

        email_sent_at: None | str | Unset
        if isinstance(self.email_sent_at, Unset):
            email_sent_at = UNSET
        elif isinstance(self.email_sent_at, datetime.datetime):
            email_sent_at = self.email_sent_at.isoformat()
        else:
            email_sent_at = self.email_sent_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "email": email,
                "role": role,
                "status": status,
                "email_delivery_status": email_delivery_status,
                "expires_at": expires_at,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if invitation_accept_url is not UNSET:
            field_dict["invitation_accept_url"] = invitation_accept_url
        if email_sent_at is not UNSET:
            field_dict["email_sent_at"] = email_sent_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = TenantMemberInvitationObject(d.pop("object"))

        id = UUID(d.pop("id"))

        email = d.pop("email")

        role = TenantMemberInvitationRole(d.pop("role"))

        status = InvitationStatus(d.pop("status"))

        email_delivery_status = InvitationEmailDeliveryStatus(d.pop("email_delivery_status"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_invitation_accept_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invitation_accept_url = _parse_invitation_accept_url(d.pop("invitation_accept_url", UNSET))

        def _parse_email_sent_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                email_sent_at_type_0 = datetime.datetime.fromisoformat(data)

                return email_sent_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        email_sent_at = _parse_email_sent_at(d.pop("email_sent_at", UNSET))

        tenant_member_invitation = cls(
            object_=object_,
            id=id,
            email=email,
            role=role,
            status=status,
            email_delivery_status=email_delivery_status,
            expires_at=expires_at,
            created_at=created_at,
            updated_at=updated_at,
            invitation_accept_url=invitation_accept_url,
            email_sent_at=email_sent_at,
        )

        tenant_member_invitation.additional_properties = d
        return tenant_member_invitation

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
