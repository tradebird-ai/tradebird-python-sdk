from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ConnectionActionProperty")


@_attrs_define
class ConnectionActionProperty:
    """
    Attributes:
        name (str):
        type_ (str):
        label (str):
        description (str):
        optional (bool):
        remote_options (bool):
        reload_props (bool):
        options (Any):
        default (Any):
        app (str | Unset):
        hidden (bool | Unset):
        disabled (bool | Unset):
        format_ (str | Unset):
    """

    name: str
    type_: str
    label: str
    description: str
    optional: bool
    remote_options: bool
    reload_props: bool
    options: Any
    default: Any
    app: str | Unset = UNSET
    hidden: bool | Unset = UNSET
    disabled: bool | Unset = UNSET
    format_: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        type_ = self.type_

        label = self.label

        description = self.description

        optional = self.optional

        remote_options = self.remote_options

        reload_props = self.reload_props

        options = self.options

        default = self.default

        app = self.app

        hidden = self.hidden

        disabled = self.disabled

        format_ = self.format_

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "type": type_,
                "label": label,
                "description": description,
                "optional": optional,
                "remoteOptions": remote_options,
                "reloadProps": reload_props,
                "options": options,
                "default": default,
            }
        )
        if app is not UNSET:
            field_dict["app"] = app
        if hidden is not UNSET:
            field_dict["hidden"] = hidden
        if disabled is not UNSET:
            field_dict["disabled"] = disabled
        if format_ is not UNSET:
            field_dict["format"] = format_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        type_ = d.pop("type")

        label = d.pop("label")

        description = d.pop("description")

        optional = d.pop("optional")

        remote_options = d.pop("remoteOptions")

        reload_props = d.pop("reloadProps")

        options = d.pop("options")

        default = d.pop("default")

        app = d.pop("app", UNSET)

        hidden = d.pop("hidden", UNSET)

        disabled = d.pop("disabled", UNSET)

        format_ = d.pop("format", UNSET)

        connection_action_property = cls(
            name=name,
            type_=type_,
            label=label,
            description=description,
            optional=optional,
            remote_options=remote_options,
            reload_props=reload_props,
            options=options,
            default=default,
            app=app,
            hidden=hidden,
            disabled=disabled,
            format_=format_,
        )

        return connection_action_property
