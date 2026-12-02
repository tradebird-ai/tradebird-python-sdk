from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.personal_account_profile_preferred_locale import PersonalAccountProfilePreferredLocale

T = TypeVar("T", bound="PersonalAccountProfile")


@_attrs_define
class PersonalAccountProfile:
    """
    Attributes:
        id (UUID):
        email (str):
        display_name (str):
        preferred_locale (PersonalAccountProfilePreferredLocale):
    """

    id: UUID
    email: str
    display_name: str
    preferred_locale: PersonalAccountProfilePreferredLocale

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        email = self.email

        display_name = self.display_name

        preferred_locale = self.preferred_locale.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "email": email,
                "display_name": display_name,
                "preferred_locale": preferred_locale,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        email = d.pop("email")

        display_name = d.pop("display_name")

        preferred_locale = PersonalAccountProfilePreferredLocale(d.pop("preferred_locale"))

        personal_account_profile = cls(
            id=id,
            email=email,
            display_name=display_name,
            preferred_locale=preferred_locale,
        )

        return personal_account_profile
