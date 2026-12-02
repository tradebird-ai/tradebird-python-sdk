from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.company_lead_state import CompanyLeadState
from ..types import UNSET, Unset

T = TypeVar("T", bound="CompanyLead")


@_attrs_define
class CompanyLead:
    """
    Attributes:
        id (UUID):
        captured_at (datetime.datetime):
        state (CompanyLeadState):
        net_eur_cents (int):
        released_at (datetime.datetime | Unset):
        contact_name (str | Unset):
        contact_email (str | Unset):
        request (str | Unset):
        session_id (UUID | Unset):
        invoice_id (str | Unset):
    """

    id: UUID
    captured_at: datetime.datetime
    state: CompanyLeadState
    net_eur_cents: int
    released_at: datetime.datetime | Unset = UNSET
    contact_name: str | Unset = UNSET
    contact_email: str | Unset = UNSET
    request: str | Unset = UNSET
    session_id: UUID | Unset = UNSET
    invoice_id: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        captured_at = self.captured_at.isoformat()

        state = self.state.value

        net_eur_cents = self.net_eur_cents

        released_at: str | Unset = UNSET
        if not isinstance(self.released_at, Unset):
            released_at = self.released_at.isoformat()

        contact_name = self.contact_name

        contact_email = self.contact_email

        request = self.request

        session_id: str | Unset = UNSET
        if not isinstance(self.session_id, Unset):
            session_id = str(self.session_id)

        invoice_id = self.invoice_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "captured_at": captured_at,
                "state": state,
                "net_eur_cents": net_eur_cents,
            }
        )
        if released_at is not UNSET:
            field_dict["released_at"] = released_at
        if contact_name is not UNSET:
            field_dict["contact_name"] = contact_name
        if contact_email is not UNSET:
            field_dict["contact_email"] = contact_email
        if request is not UNSET:
            field_dict["request"] = request
        if session_id is not UNSET:
            field_dict["session_id"] = session_id
        if invoice_id is not UNSET:
            field_dict["invoice_id"] = invoice_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))

        captured_at = datetime.datetime.fromisoformat(d.pop("captured_at"))

        state = CompanyLeadState(d.pop("state"))

        net_eur_cents = d.pop("net_eur_cents")

        _released_at = d.pop("released_at", UNSET)
        released_at: datetime.datetime | Unset
        if isinstance(_released_at, Unset):
            released_at = UNSET
        else:
            released_at = datetime.datetime.fromisoformat(_released_at)

        contact_name = d.pop("contact_name", UNSET)

        contact_email = d.pop("contact_email", UNSET)

        request = d.pop("request", UNSET)

        _session_id = d.pop("session_id", UNSET)
        session_id: UUID | Unset
        if isinstance(_session_id, Unset):
            session_id = UNSET
        else:
            session_id = UUID(_session_id)

        invoice_id = d.pop("invoice_id", UNSET)

        company_lead = cls(
            id=id,
            captured_at=captured_at,
            state=state,
            net_eur_cents=net_eur_cents,
            released_at=released_at,
            contact_name=contact_name,
            contact_email=contact_email,
            request=request,
            session_id=session_id,
            invoice_id=invoice_id,
        )

        return company_lead
