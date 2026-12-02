from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sales_email_delivery import SalesEmailDelivery


T = TypeVar("T", bound="SalesRouting")


@_attrs_define
class SalesRouting:
    """
    Attributes:
        user_ids (list[UUID]):
        notification_email (str | Unset): One person or shared email address for contextual sales handovers. Empty
            disables email; omit to preserve. Receiving an email grants no inquiry access or reply-by-email capability.
        email_delivery (SalesEmailDelivery | Unset):
        notification_destination_ids (list[UUID] | Unset): Company-selected people or channels for contextual sales
            handovers. These destinations receive no private reasoning or action authority. Omit to preserve existing
            selections.
        channel_destination_id (UUID | Unset): Optional team destination for fixed inquiry status notices. Detailed
            conversation content and approvals remain private.
        sales_agent_id (UUID | Unset): Published supplier-response agent explicitly selected by an administrator. Omit
            to disable automatic supplier responses.
        group_id (UUID | Unset):
    """

    user_ids: list[UUID]
    notification_email: str | Unset = UNSET
    email_delivery: SalesEmailDelivery | Unset = UNSET
    notification_destination_ids: list[UUID] | Unset = UNSET
    channel_destination_id: UUID | Unset = UNSET
    sales_agent_id: UUID | Unset = UNSET
    group_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        user_ids = []
        for user_ids_item_data in self.user_ids:
            user_ids_item = str(user_ids_item_data)
            user_ids.append(user_ids_item)

        notification_email = self.notification_email

        email_delivery: dict[str, Any] | Unset = UNSET
        if not isinstance(self.email_delivery, Unset):
            email_delivery = self.email_delivery.to_dict()

        notification_destination_ids: list[str] | Unset = UNSET
        if not isinstance(self.notification_destination_ids, Unset):
            notification_destination_ids = []
            for notification_destination_ids_item_data in self.notification_destination_ids:
                notification_destination_ids_item = str(notification_destination_ids_item_data)
                notification_destination_ids.append(notification_destination_ids_item)

        channel_destination_id: str | Unset = UNSET
        if not isinstance(self.channel_destination_id, Unset):
            channel_destination_id = str(self.channel_destination_id)

        sales_agent_id: str | Unset = UNSET
        if not isinstance(self.sales_agent_id, Unset):
            sales_agent_id = str(self.sales_agent_id)

        group_id: str | Unset = UNSET
        if not isinstance(self.group_id, Unset):
            group_id = str(self.group_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "user_ids": user_ids,
            }
        )
        if notification_email is not UNSET:
            field_dict["notification_email"] = notification_email
        if email_delivery is not UNSET:
            field_dict["email_delivery"] = email_delivery
        if notification_destination_ids is not UNSET:
            field_dict["notification_destination_ids"] = notification_destination_ids
        if channel_destination_id is not UNSET:
            field_dict["channel_destination_id"] = channel_destination_id
        if sales_agent_id is not UNSET:
            field_dict["sales_agent_id"] = sales_agent_id
        if group_id is not UNSET:
            field_dict["group_id"] = group_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.sales_email_delivery import SalesEmailDelivery  # noqa: PLC0415

        d = dict(src_dict)
        user_ids = []
        _user_ids = d.pop("user_ids")
        for user_ids_item_data in _user_ids:
            user_ids_item = UUID(user_ids_item_data)

            user_ids.append(user_ids_item)

        notification_email = d.pop("notification_email", UNSET)

        _email_delivery = d.pop("email_delivery", UNSET)
        email_delivery: SalesEmailDelivery | Unset
        if isinstance(_email_delivery, Unset):
            email_delivery = UNSET
        else:
            email_delivery = SalesEmailDelivery.from_dict(_email_delivery)

        _notification_destination_ids = d.pop("notification_destination_ids", UNSET)
        notification_destination_ids: list[UUID] | Unset = UNSET
        if _notification_destination_ids is not UNSET:
            notification_destination_ids = []
            for notification_destination_ids_item_data in _notification_destination_ids:
                notification_destination_ids_item = UUID(notification_destination_ids_item_data)

                notification_destination_ids.append(notification_destination_ids_item)

        _channel_destination_id = d.pop("channel_destination_id", UNSET)
        channel_destination_id: UUID | Unset
        if isinstance(_channel_destination_id, Unset):
            channel_destination_id = UNSET
        else:
            channel_destination_id = UUID(_channel_destination_id)

        _sales_agent_id = d.pop("sales_agent_id", UNSET)
        sales_agent_id: UUID | Unset
        if isinstance(_sales_agent_id, Unset):
            sales_agent_id = UNSET
        else:
            sales_agent_id = UUID(_sales_agent_id)

        _group_id = d.pop("group_id", UNSET)
        group_id: UUID | Unset
        if isinstance(_group_id, Unset):
            group_id = UNSET
        else:
            group_id = UUID(_group_id)

        sales_routing = cls(
            user_ids=user_ids,
            notification_email=notification_email,
            email_delivery=email_delivery,
            notification_destination_ids=notification_destination_ids,
            channel_destination_id=channel_destination_id,
            sales_agent_id=sales_agent_id,
            group_id=group_id,
        )

        return sales_routing
