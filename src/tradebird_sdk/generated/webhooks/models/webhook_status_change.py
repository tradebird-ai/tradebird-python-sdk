from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.webhook_status_change_status import WebhookStatusChangeStatus

T = TypeVar("T", bound="WebhookStatusChange")


@_attrs_define
class WebhookStatusChange:
    """
    Attributes:
        status (WebhookStatusChangeStatus):
    """

    status: WebhookStatusChangeStatus

    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "status": status,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = WebhookStatusChangeStatus(d.pop("status"))

        webhook_status_change = cls(
            status=status,
        )

        return webhook_status_change
