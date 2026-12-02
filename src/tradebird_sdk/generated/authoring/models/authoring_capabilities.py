from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.authoring_usage import AuthoringUsage


T = TypeVar("T", bound="AuthoringCapabilities")


@_attrs_define
class AuthoringCapabilities:
    """
    Attributes:
        source_available (bool):
        coding_available (bool):
        preview_available (bool):
        build_available (bool):
        can_manage_policy (bool):
        funded_coding_available (bool | Unset):
        publish_available (bool | Unset):
        usage (AuthoringUsage | Unset): Administrator-only lifetime engineering counters. Request elapsed time includes
            waiting. Placement lifetime includes suspended storage and uncertain creation; it is not billable compute or an
            invoice. Provider metering is qualified separately.
    """

    source_available: bool
    coding_available: bool
    preview_available: bool
    build_available: bool
    can_manage_policy: bool
    funded_coding_available: bool | Unset = UNSET
    publish_available: bool | Unset = UNSET
    usage: AuthoringUsage | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        source_available = self.source_available

        coding_available = self.coding_available

        preview_available = self.preview_available

        build_available = self.build_available

        can_manage_policy = self.can_manage_policy

        funded_coding_available = self.funded_coding_available

        publish_available = self.publish_available

        usage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.usage, Unset):
            usage = self.usage.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "source_available": source_available,
                "coding_available": coding_available,
                "preview_available": preview_available,
                "build_available": build_available,
                "can_manage_policy": can_manage_policy,
            }
        )
        if funded_coding_available is not UNSET:
            field_dict["funded_coding_available"] = funded_coding_available
        if publish_available is not UNSET:
            field_dict["publish_available"] = publish_available
        if usage is not UNSET:
            field_dict["usage"] = usage

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.authoring_usage import AuthoringUsage  # noqa: PLC0415

        d = dict(src_dict)
        source_available = d.pop("source_available")

        coding_available = d.pop("coding_available")

        preview_available = d.pop("preview_available")

        build_available = d.pop("build_available")

        can_manage_policy = d.pop("can_manage_policy")

        funded_coding_available = d.pop("funded_coding_available", UNSET)

        publish_available = d.pop("publish_available", UNSET)

        _usage = d.pop("usage", UNSET)
        usage: AuthoringUsage | Unset
        if isinstance(_usage, Unset):
            usage = UNSET
        else:
            usage = AuthoringUsage.from_dict(_usage)

        authoring_capabilities = cls(
            source_available=source_available,
            coding_available=coding_available,
            preview_available=preview_available,
            build_available=build_available,
            can_manage_policy=can_manage_policy,
            funded_coding_available=funded_coding_available,
            publish_available=publish_available,
            usage=usage,
        )

        return authoring_capabilities
