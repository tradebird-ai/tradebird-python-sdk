from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.integration_key import IntegrationKey


T = TypeVar("T", bound="KeySecret")


@_attrs_define
class KeySecret:
    """
    Attributes:
        key (IntegrationKey):
        secret (str):
    """

    key: IntegrationKey
    secret: str

    def to_dict(self) -> dict[str, Any]:
        key = self.key.to_dict()

        secret = self.secret

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "secret": secret,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.integration_key import IntegrationKey  # noqa: PLC0415

        d = dict(src_dict)
        key = IntegrationKey.from_dict(d.pop("key"))

        secret = d.pop("secret")

        key_secret = cls(
            key=key,
            secret=secret,
        )

        return key_secret
