from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.coding_funding import CodingFunding
from ..types import UNSET, Unset

T = TypeVar("T", bound="CodingSession")


@_attrs_define
class CodingSession:
    """
    Attributes:
        id (UUID):
        project_id (UUID):
        owner_user_id (UUID):
        shared (bool):
        created_at (datetime.datetime):
        owned (bool):
        teaching (bool | Unset): This conversation contains guided sales teaching.
        title (str | Unset): Short label derived from the first visible user message; empty for a new conversation.
        updated_at (datetime.datetime | Unset):
        active (bool | Unset): A request is queued, running or stopping in this conversation.
        funding (CodingFunding | Unset):
    """

    id: UUID
    project_id: UUID
    owner_user_id: UUID
    shared: bool
    created_at: datetime.datetime
    owned: bool
    teaching: bool | Unset = UNSET
    title: str | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    active: bool | Unset = UNSET
    funding: CodingFunding | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        project_id = str(self.project_id)

        owner_user_id = str(self.owner_user_id)

        shared = self.shared

        created_at = self.created_at.isoformat()

        owned = self.owned

        teaching = self.teaching

        title = self.title

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        active = self.active

        funding: str | Unset = UNSET
        if not isinstance(self.funding, Unset):
            funding = self.funding.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "project_id": project_id,
                "owner_user_id": owner_user_id,
                "shared": shared,
                "created_at": created_at,
                "owned": owned,
            }
        )
        if teaching is not UNSET:
            field_dict["teaching"] = teaching
        if title is not UNSET:
            field_dict["title"] = title
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if active is not UNSET:
            field_dict["active"] = active
        if funding is not UNSET:
            field_dict["funding"] = funding

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        project_id = UUID(d.pop("project_id"))

        owner_user_id = UUID(d.pop("owner_user_id"))

        shared = d.pop("shared")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        owned = d.pop("owned")

        teaching = d.pop("teaching", UNSET)

        title = d.pop("title", UNSET)

        _updated_at = d.pop("updated_at", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)

        active = d.pop("active", UNSET)

        _funding = d.pop("funding", UNSET)
        funding: CodingFunding | Unset
        if isinstance(_funding, Unset):
            funding = UNSET
        else:
            funding = CodingFunding(_funding)

        coding_session = cls(
            id=id,
            project_id=project_id,
            owner_user_id=owner_user_id,
            shared=shared,
            created_at=created_at,
            owned=owned,
            teaching=teaching,
            title=title,
            updated_at=updated_at,
            active=active,
            funding=funding,
        )

        return coding_session
