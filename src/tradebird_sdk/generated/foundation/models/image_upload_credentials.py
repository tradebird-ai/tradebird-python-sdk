from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ImageUploadCredentials")


@_attrs_define
class ImageUploadCredentials:
    """
    Attributes:
        registry (str):
        username (str):
        password (str):
        expires_at (datetime.datetime):
    """

    registry: str
    username: str
    password: str
    expires_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        registry = self.registry

        username = self.username

        password = self.password

        expires_at = self.expires_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "registry": registry,
                "username": username,
                "password": password,
                "expires_at": expires_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        registry = d.pop("registry")

        username = d.pop("username")

        password = d.pop("password")

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        image_upload_credentials = cls(
            registry=registry,
            username=username,
            password=password,
            expires_at=expires_at,
        )

        return image_upload_credentials
