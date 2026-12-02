from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.personal_account_update_preferred_locale import PersonalAccountUpdatePreferredLocale

T = TypeVar("T", bound="PersonalAccountUpdate")


@_attrs_define
class PersonalAccountUpdate:
    """
    Attributes:
        preferred_locale (PersonalAccountUpdatePreferredLocale):
    """

    preferred_locale: PersonalAccountUpdatePreferredLocale

    def to_dict(self) -> dict[str, Any]:
        preferred_locale = self.preferred_locale.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "preferred_locale": preferred_locale,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        preferred_locale = PersonalAccountUpdatePreferredLocale(d.pop("preferred_locale"))

        personal_account_update = cls(
            preferred_locale=preferred_locale,
        )

        return personal_account_update
