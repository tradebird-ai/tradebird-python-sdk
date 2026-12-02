from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

T = TypeVar("T", bound="PersonalNotification")


@_attrs_define
class PersonalNotification:
    """
    Attributes:
        id (UUID):
        kind (str):
        priority (str):
        title (str):
        body (str):
        href (str):
        resource_type (str):
        resource_id (UUID):
        read_at (datetime.datetime | None):
        created_at (datetime.datetime):
    """

    id: UUID
    kind: str
    priority: str
    title: str
    body: str
    href: str
    resource_type: str
    resource_id: UUID
    read_at: datetime.datetime | None
    created_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        kind = self.kind

        priority = self.priority

        title = self.title

        body = self.body

        href = self.href

        resource_type = self.resource_type

        resource_id = str(self.resource_id)

        read_at: None | str
        if isinstance(self.read_at, datetime.datetime):
            read_at = self.read_at.isoformat()
        else:
            read_at = self.read_at

        created_at = self.created_at.isoformat()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "priority": priority,
                "title": title,
                "body": body,
                "href": href,
                "resource_type": resource_type,
                "resource_id": resource_id,
                "read_at": read_at,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        kind = d.pop("kind")

        priority = d.pop("priority")

        title = d.pop("title")

        body = d.pop("body")

        href = d.pop("href")

        resource_type = d.pop("resource_type")

        resource_id = UUID(d.pop("resource_id"))

        def _parse_read_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                read_at_type_0 = datetime.datetime.fromisoformat(data)

                return read_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        read_at = _parse_read_at(d.pop("read_at"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        personal_notification = cls(
            id=id,
            kind=kind,
            priority=priority,
            title=title,
            body=body,
            href=href,
            resource_type=resource_type,
            resource_id=resource_id,
            read_at=read_at,
            created_at=created_at,
        )

        return personal_notification
