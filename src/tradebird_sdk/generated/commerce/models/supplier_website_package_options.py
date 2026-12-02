from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.supplier_website_corners import SupplierWebsiteCorners
from ..models.supplier_website_mode import SupplierWebsiteMode
from ..models.supplier_website_package_options_locale import SupplierWebsitePackageOptionsLocale
from ..models.supplier_website_package_options_theme import SupplierWebsitePackageOptionsTheme
from ..types import UNSET, Unset

T = TypeVar("T", bound="SupplierWebsitePackageOptions")


@_attrs_define
class SupplierWebsitePackageOptions:
    """
    Attributes:
        locale (SupplierWebsitePackageOptionsLocale | Unset):  Default: SupplierWebsitePackageOptionsLocale.EN.
        theme (SupplierWebsitePackageOptionsTheme | Unset):  Default: SupplierWebsitePackageOptionsTheme.LIGHT.
        mode (SupplierWebsiteMode | Unset): Install-code presentation only. Does not publish, disable the agent, install
            anything or grant inquiry authority.
        accent_color (str | Unset): Supplier button background. Text contrast is selected automatically. Omit for a
            neutral default.
        corners (SupplierWebsiteCorners | Unset):
    """

    locale: SupplierWebsitePackageOptionsLocale | Unset = SupplierWebsitePackageOptionsLocale.EN
    theme: SupplierWebsitePackageOptionsTheme | Unset = SupplierWebsitePackageOptionsTheme.LIGHT
    mode: SupplierWebsiteMode | Unset = UNSET
    accent_color: str | Unset = UNSET
    corners: SupplierWebsiteCorners | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        locale: str | Unset = UNSET
        if not isinstance(self.locale, Unset):
            locale = self.locale.value

        theme: str | Unset = UNSET
        if not isinstance(self.theme, Unset):
            theme = self.theme.value

        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode.value

        accent_color = self.accent_color

        corners: str | Unset = UNSET
        if not isinstance(self.corners, Unset):
            corners = self.corners.value

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if locale is not UNSET:
            field_dict["locale"] = locale
        if theme is not UNSET:
            field_dict["theme"] = theme
        if mode is not UNSET:
            field_dict["mode"] = mode
        if accent_color is not UNSET:
            field_dict["accent_color"] = accent_color
        if corners is not UNSET:
            field_dict["corners"] = corners

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _locale = d.pop("locale", UNSET)
        locale: SupplierWebsitePackageOptionsLocale | Unset
        if isinstance(_locale, Unset):
            locale = UNSET
        else:
            locale = SupplierWebsitePackageOptionsLocale(_locale)

        _theme = d.pop("theme", UNSET)
        theme: SupplierWebsitePackageOptionsTheme | Unset
        if isinstance(_theme, Unset):
            theme = UNSET
        else:
            theme = SupplierWebsitePackageOptionsTheme(_theme)

        _mode = d.pop("mode", UNSET)
        mode: SupplierWebsiteMode | Unset
        if isinstance(_mode, Unset):
            mode = UNSET
        else:
            mode = SupplierWebsiteMode(_mode)

        accent_color = d.pop("accent_color", UNSET)

        _corners = d.pop("corners", UNSET)
        corners: SupplierWebsiteCorners | Unset
        if isinstance(_corners, Unset):
            corners = UNSET
        else:
            corners = SupplierWebsiteCorners(_corners)

        supplier_website_package_options = cls(
            locale=locale,
            theme=theme,
            mode=mode,
            accent_color=accent_color,
            corners=corners,
        )

        return supplier_website_package_options
