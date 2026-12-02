from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.buying_space_seller_lane_status import BuyingSpaceSellerLaneStatus
from ..models.buying_space_seller_object import BuyingSpaceSellerObject
from ..models.buying_space_seller_readiness import BuyingSpaceSellerReadiness
from ..models.buying_space_seller_source_kind import BuyingSpaceSellerSourceKind
from ..models.buying_space_seller_state import BuyingSpaceSellerState
from ..models.invitation_email_delivery_status import InvitationEmailDeliveryStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="BuyingSpaceSeller")


@_attrs_define
class BuyingSpaceSeller:
    """
    Attributes:
        object_ (BuyingSpaceSellerObject):
        id (UUID):
        buying_space_id (UUID):
        seller_name (str):
        source_kind (BuyingSpaceSellerSourceKind):
        lane_status (BuyingSpaceSellerLaneStatus):
        readiness (BuyingSpaceSellerReadiness):
        needs_buyer (bool):
        state (BuyingSpaceSellerState):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        seller_website (None | str | Unset):
        seller_email (None | str | Unset):
        seller_notes (str | Unset):
        recipient_email (None | str | Unset):
        recipient_name (None | str | Unset):
        notes (None | str | Unset):
        invitation_id (None | Unset | UUID):
        connection_id (None | Unset | UUID):
        session_id (None | Unset | UUID):
        marketplace_company_id (None | Unset | UUID):
        seller_tenant_id (None | Unset | UUID):
        fit_summary (str | Unset):
        lane_summary (str | Unset):
        next_action (str | Unset):
        latest_response_at (datetime.datetime | None | Unset):
        invitation_accept_url (None | str | Unset): Shareable acceptance URL when an invitation exists.
        email_delivery_status (InvitationEmailDeliveryStatus | Unset): Email submission and delivery outcome. Sent means
            submitted to the provider; delivered means accepted by the recipient server. Failed includes bounce,
            suppression, complaint, and send failure.
        email_sent_at (datetime.datetime | None | Unset):
    """

    object_: BuyingSpaceSellerObject
    id: UUID
    buying_space_id: UUID
    seller_name: str
    source_kind: BuyingSpaceSellerSourceKind
    lane_status: BuyingSpaceSellerLaneStatus
    readiness: BuyingSpaceSellerReadiness
    needs_buyer: bool
    state: BuyingSpaceSellerState
    created_at: datetime.datetime
    updated_at: datetime.datetime
    seller_website: None | str | Unset = UNSET
    seller_email: None | str | Unset = UNSET
    seller_notes: str | Unset = UNSET
    recipient_email: None | str | Unset = UNSET
    recipient_name: None | str | Unset = UNSET
    notes: None | str | Unset = UNSET
    invitation_id: None | Unset | UUID = UNSET
    connection_id: None | Unset | UUID = UNSET
    session_id: None | Unset | UUID = UNSET
    marketplace_company_id: None | Unset | UUID = UNSET
    seller_tenant_id: None | Unset | UUID = UNSET
    fit_summary: str | Unset = UNSET
    lane_summary: str | Unset = UNSET
    next_action: str | Unset = UNSET
    latest_response_at: datetime.datetime | None | Unset = UNSET
    invitation_accept_url: None | str | Unset = UNSET
    email_delivery_status: InvitationEmailDeliveryStatus | Unset = UNSET
    email_sent_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        id = str(self.id)

        buying_space_id = str(self.buying_space_id)

        seller_name = self.seller_name

        source_kind = self.source_kind.value

        lane_status = self.lane_status.value

        readiness = self.readiness.value

        needs_buyer = self.needs_buyer

        state = self.state.value

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        seller_website: None | str | Unset
        if isinstance(self.seller_website, Unset):
            seller_website = UNSET
        else:
            seller_website = self.seller_website

        seller_email: None | str | Unset
        if isinstance(self.seller_email, Unset):
            seller_email = UNSET
        else:
            seller_email = self.seller_email

        seller_notes = self.seller_notes

        recipient_email: None | str | Unset
        if isinstance(self.recipient_email, Unset):
            recipient_email = UNSET
        else:
            recipient_email = self.recipient_email

        recipient_name: None | str | Unset
        if isinstance(self.recipient_name, Unset):
            recipient_name = UNSET
        else:
            recipient_name = self.recipient_name

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        invitation_id: None | str | Unset
        if isinstance(self.invitation_id, Unset):
            invitation_id = UNSET
        elif isinstance(self.invitation_id, UUID):
            invitation_id = str(self.invitation_id)
        else:
            invitation_id = self.invitation_id

        connection_id: None | str | Unset
        if isinstance(self.connection_id, Unset):
            connection_id = UNSET
        elif isinstance(self.connection_id, UUID):
            connection_id = str(self.connection_id)
        else:
            connection_id = self.connection_id

        session_id: None | str | Unset
        if isinstance(self.session_id, Unset):
            session_id = UNSET
        elif isinstance(self.session_id, UUID):
            session_id = str(self.session_id)
        else:
            session_id = self.session_id

        marketplace_company_id: None | str | Unset
        if isinstance(self.marketplace_company_id, Unset):
            marketplace_company_id = UNSET
        elif isinstance(self.marketplace_company_id, UUID):
            marketplace_company_id = str(self.marketplace_company_id)
        else:
            marketplace_company_id = self.marketplace_company_id

        seller_tenant_id: None | str | Unset
        if isinstance(self.seller_tenant_id, Unset):
            seller_tenant_id = UNSET
        elif isinstance(self.seller_tenant_id, UUID):
            seller_tenant_id = str(self.seller_tenant_id)
        else:
            seller_tenant_id = self.seller_tenant_id

        fit_summary = self.fit_summary

        lane_summary = self.lane_summary

        next_action = self.next_action

        latest_response_at: None | str | Unset
        if isinstance(self.latest_response_at, Unset):
            latest_response_at = UNSET
        elif isinstance(self.latest_response_at, datetime.datetime):
            latest_response_at = self.latest_response_at.isoformat()
        else:
            latest_response_at = self.latest_response_at

        invitation_accept_url: None | str | Unset
        if isinstance(self.invitation_accept_url, Unset):
            invitation_accept_url = UNSET
        else:
            invitation_accept_url = self.invitation_accept_url

        email_delivery_status: str | Unset = UNSET
        if not isinstance(self.email_delivery_status, Unset):
            email_delivery_status = self.email_delivery_status.value

        email_sent_at: None | str | Unset
        if isinstance(self.email_sent_at, Unset):
            email_sent_at = UNSET
        elif isinstance(self.email_sent_at, datetime.datetime):
            email_sent_at = self.email_sent_at.isoformat()
        else:
            email_sent_at = self.email_sent_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "buying_space_id": buying_space_id,
                "seller_name": seller_name,
                "source_kind": source_kind,
                "lane_status": lane_status,
                "readiness": readiness,
                "needs_buyer": needs_buyer,
                "state": state,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if seller_website is not UNSET:
            field_dict["seller_website"] = seller_website
        if seller_email is not UNSET:
            field_dict["seller_email"] = seller_email
        if seller_notes is not UNSET:
            field_dict["seller_notes"] = seller_notes
        if recipient_email is not UNSET:
            field_dict["recipient_email"] = recipient_email
        if recipient_name is not UNSET:
            field_dict["recipient_name"] = recipient_name
        if notes is not UNSET:
            field_dict["notes"] = notes
        if invitation_id is not UNSET:
            field_dict["invitation_id"] = invitation_id
        if connection_id is not UNSET:
            field_dict["connection_id"] = connection_id
        if session_id is not UNSET:
            field_dict["session_id"] = session_id
        if marketplace_company_id is not UNSET:
            field_dict["marketplace_company_id"] = marketplace_company_id
        if seller_tenant_id is not UNSET:
            field_dict["seller_tenant_id"] = seller_tenant_id
        if fit_summary is not UNSET:
            field_dict["fit_summary"] = fit_summary
        if lane_summary is not UNSET:
            field_dict["lane_summary"] = lane_summary
        if next_action is not UNSET:
            field_dict["next_action"] = next_action
        if latest_response_at is not UNSET:
            field_dict["latest_response_at"] = latest_response_at
        if invitation_accept_url is not UNSET:
            field_dict["invitation_accept_url"] = invitation_accept_url
        if email_delivery_status is not UNSET:
            field_dict["email_delivery_status"] = email_delivery_status
        if email_sent_at is not UNSET:
            field_dict["email_sent_at"] = email_sent_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        object_ = BuyingSpaceSellerObject(d.pop("object"))

        id = UUID(d.pop("id"))

        buying_space_id = UUID(d.pop("buying_space_id"))

        seller_name = d.pop("seller_name")

        source_kind = BuyingSpaceSellerSourceKind(d.pop("source_kind"))

        lane_status = BuyingSpaceSellerLaneStatus(d.pop("lane_status"))

        readiness = BuyingSpaceSellerReadiness(d.pop("readiness"))

        needs_buyer = d.pop("needs_buyer")

        state = BuyingSpaceSellerState(d.pop("state"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

        def _parse_seller_website(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        seller_website = _parse_seller_website(d.pop("seller_website", UNSET))

        def _parse_seller_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        seller_email = _parse_seller_email(d.pop("seller_email", UNSET))

        seller_notes = d.pop("seller_notes", UNSET)

        def _parse_recipient_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        recipient_email = _parse_recipient_email(d.pop("recipient_email", UNSET))

        def _parse_recipient_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        recipient_name = _parse_recipient_name(d.pop("recipient_name", UNSET))

        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))

        def _parse_invitation_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                invitation_id_type_0 = UUID(data)

                return invitation_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        invitation_id = _parse_invitation_id(d.pop("invitation_id", UNSET))

        def _parse_connection_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                connection_id_type_0 = UUID(data)

                return connection_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        connection_id = _parse_connection_id(d.pop("connection_id", UNSET))

        def _parse_session_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                session_id_type_0 = UUID(data)

                return session_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        session_id = _parse_session_id(d.pop("session_id", UNSET))

        def _parse_marketplace_company_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                marketplace_company_id_type_0 = UUID(data)

                return marketplace_company_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        marketplace_company_id = _parse_marketplace_company_id(
            d.pop("marketplace_company_id", UNSET)
        )

        def _parse_seller_tenant_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                seller_tenant_id_type_0 = UUID(data)

                return seller_tenant_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        seller_tenant_id = _parse_seller_tenant_id(d.pop("seller_tenant_id", UNSET))

        fit_summary = d.pop("fit_summary", UNSET)

        lane_summary = d.pop("lane_summary", UNSET)

        next_action = d.pop("next_action", UNSET)

        def _parse_latest_response_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                latest_response_at_type_0 = datetime.datetime.fromisoformat(data)

                return latest_response_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        latest_response_at = _parse_latest_response_at(d.pop("latest_response_at", UNSET))

        def _parse_invitation_accept_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invitation_accept_url = _parse_invitation_accept_url(d.pop("invitation_accept_url", UNSET))

        _email_delivery_status = d.pop("email_delivery_status", UNSET)
        email_delivery_status: InvitationEmailDeliveryStatus | Unset
        if isinstance(_email_delivery_status, Unset):
            email_delivery_status = UNSET
        else:
            email_delivery_status = InvitationEmailDeliveryStatus(_email_delivery_status)

        def _parse_email_sent_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                email_sent_at_type_0 = datetime.datetime.fromisoformat(data)

                return email_sent_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        email_sent_at = _parse_email_sent_at(d.pop("email_sent_at", UNSET))

        buying_space_seller = cls(
            object_=object_,
            id=id,
            buying_space_id=buying_space_id,
            seller_name=seller_name,
            source_kind=source_kind,
            lane_status=lane_status,
            readiness=readiness,
            needs_buyer=needs_buyer,
            state=state,
            created_at=created_at,
            updated_at=updated_at,
            seller_website=seller_website,
            seller_email=seller_email,
            seller_notes=seller_notes,
            recipient_email=recipient_email,
            recipient_name=recipient_name,
            notes=notes,
            invitation_id=invitation_id,
            connection_id=connection_id,
            session_id=session_id,
            marketplace_company_id=marketplace_company_id,
            seller_tenant_id=seller_tenant_id,
            fit_summary=fit_summary,
            lane_summary=lane_summary,
            next_action=next_action,
            latest_response_at=latest_response_at,
            invitation_accept_url=invitation_accept_url,
            email_delivery_status=email_delivery_status,
            email_sent_at=email_sent_at,
        )

        buying_space_seller.additional_properties = d
        return buying_space_seller

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
