from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.session_participant_role import SessionParticipantRole
from ..types import UNSET, Unset

T = TypeVar("T", bound="SessionHumanParticipant")


@_attrs_define
class SessionHumanParticipant:
    """
    Attributes:
        user_id (UUID):
        tenant_id (UUID):
        role (SessionParticipantRole):
        display_name (str):
        email (None | str | Unset):
        avatar_url (None | str | Unset):
    """

    user_id: UUID
    tenant_id: UUID
    role: SessionParticipantRole
    display_name: str
    email: None | str | Unset = UNSET
    avatar_url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        user_id = str(self.user_id)

        tenant_id = str(self.tenant_id)

        role = self.role.value

        display_name = self.display_name

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        avatar_url: None | str | Unset
        if isinstance(self.avatar_url, Unset):
            avatar_url = UNSET
        else:
            avatar_url = self.avatar_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "user_id": user_id,
                "tenant_id": tenant_id,
                "role": role,
                "display_name": display_name,
            }
        )
        if email is not UNSET:
            field_dict["email"] = email
        if avatar_url is not UNSET:
            field_dict["avatar_url"] = avatar_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        user_id = UUID(d.pop("user_id"))

        tenant_id = UUID(d.pop("tenant_id"))

        role = SessionParticipantRole(d.pop("role"))

        display_name = d.pop("display_name")

        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))

        def _parse_avatar_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        avatar_url = _parse_avatar_url(d.pop("avatar_url", UNSET))

        session_human_participant = cls(
            user_id=user_id,
            tenant_id=tenant_id,
            role=role,
            display_name=display_name,
            email=email,
            avatar_url=avatar_url,
        )

        session_human_participant.additional_properties = d
        return session_human_participant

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
