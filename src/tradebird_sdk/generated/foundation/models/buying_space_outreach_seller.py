from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.buying_space_outreach_dispatch_status import BuyingSpaceOutreachDispatchStatus
from ..models.buying_space_outreach_route_kind import BuyingSpaceOutreachRouteKind
from ..models.buying_space_outreach_seller_object import BuyingSpaceOutreachSellerObject
from ..models.buying_space_seller_lane_status import BuyingSpaceSellerLaneStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.marketplace_product_offering_attachment import (
        MarketplaceProductOfferingAttachment,
    )
    from ..models.marketplace_service_offering_attachment import (
        MarketplaceServiceOfferingAttachment,
    )


T = TypeVar("T", bound="BuyingSpaceOutreachSeller")


@_attrs_define
class BuyingSpaceOutreachSeller:
    """
    Attributes:
        object_ (BuyingSpaceOutreachSellerObject):
        id (UUID):
        outreach_batch_id (UUID):
        buying_space_seller_id (UUID):
        seller_name (str):
        lane_status (BuyingSpaceSellerLaneStatus):
        route_kind (BuyingSpaceOutreachRouteKind):
        route_token (str):
        dispatch_status (BuyingSpaceOutreachDispatchStatus):
        created_at (datetime.datetime):
        updated_at (datetime.datetime):
        seller_tenant_id (None | Unset | UUID):
        marketplace_company_id (None | Unset | UUID):
        trade_session_id (None | Unset | UUID):
        buyer_message_id (None | Unset | UUID):
        recipient_label (str | Unset):
        email_subject (str | Unset): Read-only transport-generated email subject, in the review locale before approval.
        notifies_current_user (bool | Unset): Whether supplier replies notify the current viewer as session creator.
        recipient_email (None | str | Unset):
        approved_message (str | Unset):
        offering (MarketplaceProductOfferingAttachment | MarketplaceServiceOfferingAttachment | Unset):
        failure_code (str | Unset):
        seller_specific_message (str | Unset):
        private_selection_reason (str | Unset):
        latest_summary (str | Unset):
        missing_information (list[str] | Unset):
        fit_summary (str | Unset):
        lane_summary (str | Unset):
        next_action (str | Unset):
        dispatched_at (datetime.datetime | None | Unset):
        delivered_at (datetime.datetime | None | Unset):
        replied_at (datetime.datetime | None | Unset):
        joined_at (datetime.datetime | None | Unset):
    """

    object_: BuyingSpaceOutreachSellerObject
    id: UUID
    outreach_batch_id: UUID
    buying_space_seller_id: UUID
    seller_name: str
    lane_status: BuyingSpaceSellerLaneStatus
    route_kind: BuyingSpaceOutreachRouteKind
    route_token: str
    dispatch_status: BuyingSpaceOutreachDispatchStatus
    created_at: datetime.datetime
    updated_at: datetime.datetime
    seller_tenant_id: None | Unset | UUID = UNSET
    marketplace_company_id: None | Unset | UUID = UNSET
    trade_session_id: None | Unset | UUID = UNSET
    buyer_message_id: None | Unset | UUID = UNSET
    recipient_label: str | Unset = UNSET
    email_subject: str | Unset = UNSET
    notifies_current_user: bool | Unset = UNSET
    recipient_email: None | str | Unset = UNSET
    approved_message: str | Unset = UNSET
    offering: (
        MarketplaceProductOfferingAttachment | MarketplaceServiceOfferingAttachment | Unset
    ) = UNSET
    failure_code: str | Unset = UNSET
    seller_specific_message: str | Unset = UNSET
    private_selection_reason: str | Unset = UNSET
    latest_summary: str | Unset = UNSET
    missing_information: list[str] | Unset = UNSET
    fit_summary: str | Unset = UNSET
    lane_summary: str | Unset = UNSET
    next_action: str | Unset = UNSET
    dispatched_at: datetime.datetime | None | Unset = UNSET
    delivered_at: datetime.datetime | None | Unset = UNSET
    replied_at: datetime.datetime | None | Unset = UNSET
    joined_at: datetime.datetime | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.marketplace_product_offering_attachment import (
            MarketplaceProductOfferingAttachment,  # noqa: PLC0415
        )

        object_ = self.object_.value

        id = str(self.id)

        outreach_batch_id = str(self.outreach_batch_id)

        buying_space_seller_id = str(self.buying_space_seller_id)

        seller_name = self.seller_name

        lane_status = self.lane_status.value

        route_kind = self.route_kind.value

        route_token = self.route_token

        dispatch_status = self.dispatch_status.value

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        seller_tenant_id: None | str | Unset
        if isinstance(self.seller_tenant_id, Unset):
            seller_tenant_id = UNSET
        elif isinstance(self.seller_tenant_id, UUID):
            seller_tenant_id = str(self.seller_tenant_id)
        else:
            seller_tenant_id = self.seller_tenant_id

        marketplace_company_id: None | str | Unset
        if isinstance(self.marketplace_company_id, Unset):
            marketplace_company_id = UNSET
        elif isinstance(self.marketplace_company_id, UUID):
            marketplace_company_id = str(self.marketplace_company_id)
        else:
            marketplace_company_id = self.marketplace_company_id

        trade_session_id: None | str | Unset
        if isinstance(self.trade_session_id, Unset):
            trade_session_id = UNSET
        elif isinstance(self.trade_session_id, UUID):
            trade_session_id = str(self.trade_session_id)
        else:
            trade_session_id = self.trade_session_id

        buyer_message_id: None | str | Unset
        if isinstance(self.buyer_message_id, Unset):
            buyer_message_id = UNSET
        elif isinstance(self.buyer_message_id, UUID):
            buyer_message_id = str(self.buyer_message_id)
        else:
            buyer_message_id = self.buyer_message_id

        recipient_label = self.recipient_label

        email_subject = self.email_subject

        notifies_current_user = self.notifies_current_user

        recipient_email: None | str | Unset
        if isinstance(self.recipient_email, Unset):
            recipient_email = UNSET
        else:
            recipient_email = self.recipient_email

        approved_message = self.approved_message

        offering: dict[str, Any] | Unset
        if isinstance(self.offering, Unset):
            offering = UNSET
        elif isinstance(self.offering, MarketplaceProductOfferingAttachment):
            offering = self.offering.to_dict()
        else:
            offering = self.offering.to_dict()

        failure_code = self.failure_code

        seller_specific_message = self.seller_specific_message

        private_selection_reason = self.private_selection_reason

        latest_summary = self.latest_summary

        missing_information: list[str] | Unset = UNSET
        if not isinstance(self.missing_information, Unset):
            missing_information = self.missing_information

        fit_summary = self.fit_summary

        lane_summary = self.lane_summary

        next_action = self.next_action

        dispatched_at: None | str | Unset
        if isinstance(self.dispatched_at, Unset):
            dispatched_at = UNSET
        elif isinstance(self.dispatched_at, datetime.datetime):
            dispatched_at = self.dispatched_at.isoformat()
        else:
            dispatched_at = self.dispatched_at

        delivered_at: None | str | Unset
        if isinstance(self.delivered_at, Unset):
            delivered_at = UNSET
        elif isinstance(self.delivered_at, datetime.datetime):
            delivered_at = self.delivered_at.isoformat()
        else:
            delivered_at = self.delivered_at

        replied_at: None | str | Unset
        if isinstance(self.replied_at, Unset):
            replied_at = UNSET
        elif isinstance(self.replied_at, datetime.datetime):
            replied_at = self.replied_at.isoformat()
        else:
            replied_at = self.replied_at

        joined_at: None | str | Unset
        if isinstance(self.joined_at, Unset):
            joined_at = UNSET
        elif isinstance(self.joined_at, datetime.datetime):
            joined_at = self.joined_at.isoformat()
        else:
            joined_at = self.joined_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "id": id,
                "outreach_batch_id": outreach_batch_id,
                "buying_space_seller_id": buying_space_seller_id,
                "seller_name": seller_name,
                "lane_status": lane_status,
                "route_kind": route_kind,
                "route_token": route_token,
                "dispatch_status": dispatch_status,
                "created_at": created_at,
                "updated_at": updated_at,
            }
        )
        if seller_tenant_id is not UNSET:
            field_dict["seller_tenant_id"] = seller_tenant_id
        if marketplace_company_id is not UNSET:
            field_dict["marketplace_company_id"] = marketplace_company_id
        if trade_session_id is not UNSET:
            field_dict["trade_session_id"] = trade_session_id
        if buyer_message_id is not UNSET:
            field_dict["buyer_message_id"] = buyer_message_id
        if recipient_label is not UNSET:
            field_dict["recipient_label"] = recipient_label
        if email_subject is not UNSET:
            field_dict["email_subject"] = email_subject
        if notifies_current_user is not UNSET:
            field_dict["notifies_current_user"] = notifies_current_user
        if recipient_email is not UNSET:
            field_dict["recipient_email"] = recipient_email
        if approved_message is not UNSET:
            field_dict["approved_message"] = approved_message
        if offering is not UNSET:
            field_dict["offering"] = offering
        if failure_code is not UNSET:
            field_dict["failure_code"] = failure_code
        if seller_specific_message is not UNSET:
            field_dict["seller_specific_message"] = seller_specific_message
        if private_selection_reason is not UNSET:
            field_dict["private_selection_reason"] = private_selection_reason
        if latest_summary is not UNSET:
            field_dict["latest_summary"] = latest_summary
        if missing_information is not UNSET:
            field_dict["missing_information"] = missing_information
        if fit_summary is not UNSET:
            field_dict["fit_summary"] = fit_summary
        if lane_summary is not UNSET:
            field_dict["lane_summary"] = lane_summary
        if next_action is not UNSET:
            field_dict["next_action"] = next_action
        if dispatched_at is not UNSET:
            field_dict["dispatched_at"] = dispatched_at
        if delivered_at is not UNSET:
            field_dict["delivered_at"] = delivered_at
        if replied_at is not UNSET:
            field_dict["replied_at"] = replied_at
        if joined_at is not UNSET:
            field_dict["joined_at"] = joined_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.marketplace_product_offering_attachment import (
            MarketplaceProductOfferingAttachment,  # noqa: PLC0415
        )
        from ..models.marketplace_service_offering_attachment import (
            MarketplaceServiceOfferingAttachment,  # noqa: PLC0415
        )

        d = dict(src_dict)
        object_ = BuyingSpaceOutreachSellerObject(d.pop("object"))

        id = UUID(d.pop("id"))

        outreach_batch_id = UUID(d.pop("outreach_batch_id"))

        buying_space_seller_id = UUID(d.pop("buying_space_seller_id"))

        seller_name = d.pop("seller_name")

        lane_status = BuyingSpaceSellerLaneStatus(d.pop("lane_status"))

        route_kind = BuyingSpaceOutreachRouteKind(d.pop("route_kind"))

        route_token = d.pop("route_token")

        dispatch_status = BuyingSpaceOutreachDispatchStatus(d.pop("dispatch_status"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))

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

        def _parse_trade_session_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                trade_session_id_type_0 = UUID(data)

                return trade_session_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        trade_session_id = _parse_trade_session_id(d.pop("trade_session_id", UNSET))

        def _parse_buyer_message_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                buyer_message_id_type_0 = UUID(data)

                return buyer_message_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        buyer_message_id = _parse_buyer_message_id(d.pop("buyer_message_id", UNSET))

        recipient_label = d.pop("recipient_label", UNSET)

        email_subject = d.pop("email_subject", UNSET)

        notifies_current_user = d.pop("notifies_current_user", UNSET)

        def _parse_recipient_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        recipient_email = _parse_recipient_email(d.pop("recipient_email", UNSET))

        approved_message = d.pop("approved_message", UNSET)

        def _parse_offering(
            data: object,
        ) -> MarketplaceProductOfferingAttachment | MarketplaceServiceOfferingAttachment | Unset:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_marketplace_seller_offering_attachment_type_0 = (
                    MarketplaceProductOfferingAttachment.from_dict(data)
                )

                return componentsschemas_marketplace_seller_offering_attachment_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_marketplace_seller_offering_attachment_type_1 = (
                MarketplaceServiceOfferingAttachment.from_dict(data)
            )

            return componentsschemas_marketplace_seller_offering_attachment_type_1

        offering = _parse_offering(d.pop("offering", UNSET))

        failure_code = d.pop("failure_code", UNSET)

        seller_specific_message = d.pop("seller_specific_message", UNSET)

        private_selection_reason = d.pop("private_selection_reason", UNSET)

        latest_summary = d.pop("latest_summary", UNSET)

        missing_information = cast(list[str], d.pop("missing_information", UNSET))

        fit_summary = d.pop("fit_summary", UNSET)

        lane_summary = d.pop("lane_summary", UNSET)

        next_action = d.pop("next_action", UNSET)

        def _parse_dispatched_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                dispatched_at_type_0 = datetime.datetime.fromisoformat(data)

                return dispatched_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        dispatched_at = _parse_dispatched_at(d.pop("dispatched_at", UNSET))

        def _parse_delivered_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                delivered_at_type_0 = datetime.datetime.fromisoformat(data)

                return delivered_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        delivered_at = _parse_delivered_at(d.pop("delivered_at", UNSET))

        def _parse_replied_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                replied_at_type_0 = datetime.datetime.fromisoformat(data)

                return replied_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        replied_at = _parse_replied_at(d.pop("replied_at", UNSET))

        def _parse_joined_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                joined_at_type_0 = datetime.datetime.fromisoformat(data)

                return joined_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        joined_at = _parse_joined_at(d.pop("joined_at", UNSET))

        buying_space_outreach_seller = cls(
            object_=object_,
            id=id,
            outreach_batch_id=outreach_batch_id,
            buying_space_seller_id=buying_space_seller_id,
            seller_name=seller_name,
            lane_status=lane_status,
            route_kind=route_kind,
            route_token=route_token,
            dispatch_status=dispatch_status,
            created_at=created_at,
            updated_at=updated_at,
            seller_tenant_id=seller_tenant_id,
            marketplace_company_id=marketplace_company_id,
            trade_session_id=trade_session_id,
            buyer_message_id=buyer_message_id,
            recipient_label=recipient_label,
            email_subject=email_subject,
            notifies_current_user=notifies_current_user,
            recipient_email=recipient_email,
            approved_message=approved_message,
            offering=offering,
            failure_code=failure_code,
            seller_specific_message=seller_specific_message,
            private_selection_reason=private_selection_reason,
            latest_summary=latest_summary,
            missing_information=missing_information,
            fit_summary=fit_summary,
            lane_summary=lane_summary,
            next_action=next_action,
            dispatched_at=dispatched_at,
            delivered_at=delivered_at,
            replied_at=replied_at,
            joined_at=joined_at,
        )

        buying_space_outreach_seller.additional_properties = d
        return buying_space_outreach_seller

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
