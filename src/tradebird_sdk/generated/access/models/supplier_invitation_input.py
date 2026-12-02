from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SupplierInvitationInput")


@_attrs_define
class SupplierInvitationInput:
    """
    Attributes:
        recipient_email (str): Email address of the person to invite.
        seller_name (str | Unset): Optional seller display name used by the buyer.
        recipient_name (str | Unset): Display name for the recipient.
        context_message (str | Unset): Optional message included in the invite email.
        buying_space_seller_id (UUID | Unset): Optional buying-space shortlist entry this invitation should open a
            session for when accepted.
        responsible_user_id (UUID | Unset): Required for a company service key. Explicit current colleague responsible
            for the resulting conversation; never the key's authenticated actor. Personal callers use their own identity.
    """

    recipient_email: str
    seller_name: str | Unset = UNSET
    recipient_name: str | Unset = UNSET
    context_message: str | Unset = UNSET
    buying_space_seller_id: UUID | Unset = UNSET
    responsible_user_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        recipient_email = self.recipient_email

        seller_name = self.seller_name

        recipient_name = self.recipient_name

        context_message = self.context_message

        buying_space_seller_id: str | Unset = UNSET
        if not isinstance(self.buying_space_seller_id, Unset):
            buying_space_seller_id = str(self.buying_space_seller_id)

        responsible_user_id: str | Unset = UNSET
        if not isinstance(self.responsible_user_id, Unset):
            responsible_user_id = str(self.responsible_user_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "recipient_email": recipient_email,
            }
        )
        if seller_name is not UNSET:
            field_dict["seller_name"] = seller_name
        if recipient_name is not UNSET:
            field_dict["recipient_name"] = recipient_name
        if context_message is not UNSET:
            field_dict["context_message"] = context_message
        if buying_space_seller_id is not UNSET:
            field_dict["buying_space_seller_id"] = buying_space_seller_id
        if responsible_user_id is not UNSET:
            field_dict["responsible_user_id"] = responsible_user_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        recipient_email = d.pop("recipient_email")

        seller_name = d.pop("seller_name", UNSET)

        recipient_name = d.pop("recipient_name", UNSET)

        context_message = d.pop("context_message", UNSET)

        _buying_space_seller_id = d.pop("buying_space_seller_id", UNSET)
        buying_space_seller_id: UUID | Unset
        if isinstance(_buying_space_seller_id, Unset):
            buying_space_seller_id = UNSET
        else:
            buying_space_seller_id = UUID(_buying_space_seller_id)

        _responsible_user_id = d.pop("responsible_user_id", UNSET)
        responsible_user_id: UUID | Unset
        if isinstance(_responsible_user_id, Unset):
            responsible_user_id = UNSET
        else:
            responsible_user_id = UUID(_responsible_user_id)

        supplier_invitation_input = cls(
            recipient_email=recipient_email,
            seller_name=seller_name,
            recipient_name=recipient_name,
            context_message=context_message,
            buying_space_seller_id=buying_space_seller_id,
            responsible_user_id=responsible_user_id,
        )

        supplier_invitation_input.additional_properties = d
        return supplier_invitation_input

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
