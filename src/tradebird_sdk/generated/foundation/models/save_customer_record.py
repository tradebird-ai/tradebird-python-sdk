from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.save_customer_record_kind import SaveCustomerRecordKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="SaveCustomerRecord")


@_attrs_define
class SaveCustomerRecord:
    """
    Attributes:
        kind (SaveCustomerRecordKind):
        name (str):
        email (str):
        domain (str):
        phone (str):
        notes (str):
        expected_revision (int):
        company_id (UUID | Unset):
        owner_user_id (UUID | Unset):
    """

    kind: SaveCustomerRecordKind
    name: str
    email: str
    domain: str
    phone: str
    notes: str
    expected_revision: int
    company_id: UUID | Unset = UNSET
    owner_user_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        name = self.name

        email = self.email

        domain = self.domain

        phone = self.phone

        notes = self.notes

        expected_revision = self.expected_revision

        company_id: str | Unset = UNSET
        if not isinstance(self.company_id, Unset):
            company_id = str(self.company_id)

        owner_user_id: str | Unset = UNSET
        if not isinstance(self.owner_user_id, Unset):
            owner_user_id = str(self.owner_user_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "name": name,
                "email": email,
                "domain": domain,
                "phone": phone,
                "notes": notes,
                "expected_revision": expected_revision,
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
        kind = SaveCustomerRecordKind(d.pop("kind"))

        name = d.pop("name")

        email = d.pop("email")

        domain = d.pop("domain")

        phone = d.pop("phone")

        notes = d.pop("notes")

        expected_revision = d.pop("expected_revision")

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

        save_customer_record = cls(
            kind=kind,
            name=name,
            email=email,
            domain=domain,
            phone=phone,
            notes=notes,
            expected_revision=expected_revision,
            company_id=company_id,
            owner_user_id=owner_user_id,
        )

        return save_customer_record
