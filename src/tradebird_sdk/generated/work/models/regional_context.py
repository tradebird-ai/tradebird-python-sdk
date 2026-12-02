from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="RegionalContext")


@_attrs_define
class RegionalContext:
    """Optional client regional hints, never identity, exact location or authority. Only used for the requesting person's
    root conversation.

        Attributes:
            locale (str | Unset):
            languages (list[str] | Unset):
            timezone (str | Unset):
    """

    locale: str | Unset = UNSET
    languages: list[str] | Unset = UNSET
    timezone: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        locale = self.locale

        languages: list[str] | Unset = UNSET
        if not isinstance(self.languages, Unset):
            languages = self.languages

        timezone = self.timezone

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if locale is not UNSET:
            field_dict["locale"] = locale
        if languages is not UNSET:
            field_dict["languages"] = languages
        if timezone is not UNSET:
            field_dict["timezone"] = timezone

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        locale = d.pop("locale", UNSET)

        languages = cast(list[str], d.pop("languages", UNSET))

        timezone = d.pop("timezone", UNSET)

        regional_context = cls(
            locale=locale,
            languages=languages,
            timezone=timezone,
        )

        return regional_context
