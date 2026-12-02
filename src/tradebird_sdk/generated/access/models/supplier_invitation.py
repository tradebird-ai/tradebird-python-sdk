from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.invitation_email_delivery_status import InvitationEmailDeliveryStatus
from ..models.invitation_kind import InvitationKind
from ..models.invitation_status import InvitationStatus
from ..models.supplier_invitation_object import SupplierInvitationObject
from ..types import UNSET, Unset

T = TypeVar("T", bound="SupplierInvitation")


@_attrs_define
class SupplierInvitation:
    """
    Attributes:
        object_ (SupplierInvitationObject):
        id (UUID):
        kind (InvitationKind):
        seller_name (str): The seller display name used by the buyer.
        recipient_email (str):
        recipient_name (str):
        status (InvitationStatus):
        expires_at (datetime.datetime):
        email_delivery_status (InvitationEmailDeliveryStatus): Email submission and delivery outcome. Sent means
            submitted to the provider; delivered means accepted by the recipient server. Failed includes bounce,
            suppression, complaint, and send failure.
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        responsible_user_id (None | Unset | UUID): Current colleague responsible for a resulting conversation; separate
            from the authenticated creating actor.
        created_by_key_id (None | Unset | UUID):
        created_by_user_id (None | Unset | UUID):
        context_message (str | Unset): Optional message from the buyer to the seller.
        accepted_at (datetime.datetime | None | Unset):
        accepted_by_tenant_id (None | Unset | UUID):
        invitation_accept_url (None | str | Unset): Shareable acceptance URL. Raw invite tokens are not exposed
            separately.
        email_sent_at (datetime.datetime | None | Unset):
    """

    object_: SupplierInvitationObject
    id: UUID
    kind: InvitationKind
    seller_name: str
    recipient_email: str
    recipient_name: str
    status: InvitationStatus
    expires_at: datetime.datetime
    email_delivery_status: InvitationEmailDeliveryStatus
    created_at: datetime.datetime
    updated_at: datetime.datetime
    responsible_user_id: None | Unset | UUID = UNSET
    created_by_key_id: None | Unset | UUID = UNSET
    created_by_user_id: None | Unset | UUID = UNSET
    context_message: str | Unset = UNSET
    accepted_at: datetime.datetime | None | Unset = UNSET
    accepted_by_tenant_id: None | Unset | UUID = UNSET
    invitation_accept_url: None | str | Unset = UNSET
    email_sent_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        kind = self.kind.value

        seller_name = self.seller_name

        recipient_email = self.recipient_email

        recipient_name = self.recipient_name

        status = self.status.value

        expires_at = self.expires_at.isoformat()

        email_delivery_status = self.email_delivery_status.value

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        responsible_user_id: None | str | Unset
        if isinstance(self.responsible_user_id, Unset):
            responsible_user_id = UNSET
        elif isinstance(self.responsible_user_id, UUID):
            responsible_user_id = str(self.responsible_user_id)
        else:
            responsible_user_id = self.responsible_user_id

        created_by_key_id: None | str | Unset
        if isinstance(self.created_by_key_id, Unset):
            created_by_key_id = UNSET
        elif isinstance(self.created_by_key_id, UUID):
            created_by_key_id = str(self.created_by_key_id)
        else:
            created_by_key_id = self.created_by_key_id

        created_by_user_id: None | str | Unset
        if isinstance(self.created_by_user_id, Unset):
            created_by_user_id = UNSET
        elif isinstance(self.created_by_user_id, UUID):
            created_by_user_id = str(self.created_by_user_id)
        else:
            created_by_user_id = self.created_by_user_id

        context_message = self.context_message

        accepted_at: None | str | Unset
        if isinstance(self.accepted_at, Unset):
            accepted_at = UNSET
        elif isinstance(self.accepted_at, datetime.datetime):
            accepted_at = self.accepted_at.isoformat()
        else:
            accepted_at = self.accepted_at

        accepted_by_tenant_id: None | str | Unset
        if isinstance(self.accepted_by_tenant_id, Unset):
            accepted_by_tenant_id = UNSET
        elif isinstance(self.accepted_by_tenant_id, UUID):
            accepted_by_tenant_id = str(self.accepted_by_tenant_id)
        else:
            accepted_by_tenant_id = self.accepted_by_tenant_id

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
                "kind": kind,
                "seller_name": seller_name,
                "recipient_email": recipient_email,
                "recipient_name": recipient_name,
                "status": status,
                "expires_at": expires_at,
                "email_delivery_status": email_delivery_status,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if responsible_user_id is not UNSET:
            field_dict["responsible_user_id"] = responsible_user_id
        if created_by_key_id is not UNSET:
            field_dict["created_by_key_id"] = created_by_key_id
        if created_by_user_id is not UNSET:
            field_dict["created_by_user_id"] = created_by_user_id
        if context_message is not UNSET:
            field_dict["context_message"] = context_message
        if accepted_at is not UNSET:
            field_dict["accepted_at"] = accepted_at
        if accepted_by_tenant_id is not UNSET:
            field_dict["accepted_by_tenant_id"] = accepted_by_tenant_id
        if invitation_accept_url is not UNSET:
            field_dict["invitation_accept_url"] = invitation_accept_url
        if email_sent_at is not UNSET:
            field_dict["email_sent_at"] = email_sent_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = SupplierInvitationObject(d.pop("object"))

        id = UUID(d.pop("id"))

        kind = InvitationKind(d.pop("kind"))

        seller_name = d.pop("seller_name")

        recipient_email = d.pop("recipient_email")

        recipient_name = d.pop("recipient_name")

        status = InvitationStatus(d.pop("status"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        email_delivery_status = InvitationEmailDeliveryStatus(d.pop("email_delivery_status"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_responsible_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                responsible_user_id_type_0 = UUID(data)

                return responsible_user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        responsible_user_id = _parse_responsible_user_id(d.pop("responsible_user_id", UNSET))

        def _parse_created_by_key_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_by_key_id_type_0 = UUID(data)

                return created_by_key_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        created_by_key_id = _parse_created_by_key_id(d.pop("created_by_key_id", UNSET))

        def _parse_created_by_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                created_by_user_id_type_0 = UUID(data)

                return created_by_user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        created_by_user_id = _parse_created_by_user_id(d.pop("created_by_user_id", UNSET))

        context_message = d.pop("context_message", UNSET)

        def _parse_accepted_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                accepted_at_type_0 = datetime.datetime.fromisoformat(data)

                return accepted_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        accepted_at = _parse_accepted_at(d.pop("accepted_at", UNSET))

        def _parse_accepted_by_tenant_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                accepted_by_tenant_id_type_0 = UUID(data)

                return accepted_by_tenant_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        accepted_by_tenant_id = _parse_accepted_by_tenant_id(d.pop("accepted_by_tenant_id", UNSET))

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

        supplier_invitation = cls(
            object_=object_,
            id=id,
            kind=kind,
            seller_name=seller_name,
            recipient_email=recipient_email,
            recipient_name=recipient_name,
            status=status,
            expires_at=expires_at,
            email_delivery_status=email_delivery_status,
            created_at=created_at,
            updated_at=updated_at,
            responsible_user_id=responsible_user_id,
            created_by_key_id=created_by_key_id,
            created_by_user_id=created_by_user_id,
            context_message=context_message,
            accepted_at=accepted_at,
            accepted_by_tenant_id=accepted_by_tenant_id,
            invitation_accept_url=invitation_accept_url,
            email_sent_at=email_sent_at,
        )

        supplier_invitation.additional_properties = d
        return supplier_invitation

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
