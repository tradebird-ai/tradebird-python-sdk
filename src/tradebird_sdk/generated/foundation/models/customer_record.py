from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.customer_record_kind import CustomerRecordKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="CustomerRecord")


@_attrs_define
class CustomerRecord:
    """
    Attributes:
        id (UUID):
        kind (CustomerRecordKind):
        name (str):
        email (str):
        domain (str):
        phone (str):
        notes (str):
        revision (int):
        archived (bool):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        company_id (UUID | Unset):
        owner_user_id (UUID | Unset):
    """

    id: UUID
    kind: CustomerRecordKind
    name: str
    email: str
    domain: str
    phone: str
    notes: str
    revision: int
    archived: bool
    created_at: datetime.datetime
    updated_at: datetime.datetime
    company_id: UUID | Unset = UNSET
    owner_user_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        kind = self.kind.value

        name = self.name

        email = self.email

        domain = self.domain

        phone = self.phone

        notes = self.notes

        revision = self.revision

        archived = self.archived

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        company_id: str | Unset = UNSET
        if not isinstance(self.company_id, Unset):
            company_id = str(self.company_id)

        owner_user_id: str | Unset = UNSET
        if not isinstance(self.owner_user_id, Unset):
            owner_user_id = str(self.owner_user_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "kind": kind,
                "name": name,
                "email": email,
                "domain": domain,
                "phone": phone,
                "notes": notes,
                "revision": revision,
                "archived": archived,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if company_id is not UNSET:
            field_dict["company_id"] = company_id
        if owner_user_id is not UNSET:
            field_dict["owner_user_id"] = owner_user_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        kind = CustomerRecordKind(d.pop("kind"))

        name = d.pop("name")

        email = d.pop("email")

        domain = d.pop("domain")

        phone = d.pop("phone")

        notes = d.pop("notes")

        revision = d.pop("revision")

        archived = d.pop("archived")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        _company_id = d.pop("company_id", UNSET)
        company_id: UUID | Unset
        if isinstance(_company_id, Unset):
            company_id = UNSET
        else:
            company_id = UUID(_company_id)

        _owner_user_id = d.pop("owner_user_id", UNSET)
        owner_user_id: UUID | Unset
        if isinstance(_owner_user_id, Unset):
            owner_user_id = UNSET
        else:
            owner_user_id = UUID(_owner_user_id)

        customer_record = cls(
            id=id,
            kind=kind,
            name=name,
            email=email,
            domain=domain,
            phone=phone,
            notes=notes,
            revision=revision,
            archived=archived,
            created_at=created_at,
            updated_at=updated_at,
            company_id=company_id,
            owner_user_id=owner_user_id,
        )

        return customer_record
