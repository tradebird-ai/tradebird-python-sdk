from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.session_participant_role import SessionParticipantRole
from ..models.trade_session_workspace_object import TradeSessionWorkspaceObject

if TYPE_CHECKING:
    from ..models.plan_item import PlanItem
    from ..models.session_participants import SessionParticipants
    from ..models.session_private_chat_summary import SessionPrivateChatSummary
    from ..models.trade_session_detailed import TradeSessionDetailed


T = TypeVar("T", bound="TradeSessionWorkspace")


@_attrs_define
class TradeSessionWorkspace:
    """
    Attributes:
        object_ (TradeSessionWorkspaceObject):
        session (TradeSessionDetailed):
        my_role (SessionParticipantRole):
        participants (SessionParticipants):
        private_chats (list[SessionPrivateChatSummary]):
        plan_items (list[PlanItem]):
        shared_message_count (int):
    """

    object_: TradeSessionWorkspaceObject
    session: TradeSessionDetailed
    my_role: SessionParticipantRole
    participants: SessionParticipants
    private_chats: list[SessionPrivateChatSummary]
    plan_items: list[PlanItem]
    shared_message_count: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        session = self.session.to_dict()

        my_role = self.my_role.value

        participants = self.participants.to_dict()

        private_chats = []
        for private_chats_item_data in self.private_chats:
            private_chats_item = private_chats_item_data.to_dict()
            private_chats.append(private_chats_item)

        plan_items = []
        for plan_items_item_data in self.plan_items:
            plan_items_item = plan_items_item_data.to_dict()
            plan_items.append(plan_items_item)

        shared_message_count = self.shared_message_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "session": session,
                "my_role": my_role,
                "participants": participants,
                "private_chats": private_chats,
                "plan_items": plan_items,
                "shared_message_count": shared_message_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.plan_item import PlanItem  # noqa: PLC0415
        from ..models.session_participants import SessionParticipants  # noqa: PLC0415
        from ..models.session_private_chat_summary import SessionPrivateChatSummary  # noqa: PLC0415
        from ..models.trade_session_detailed import TradeSessionDetailed  # noqa: PLC0415

        d = dict(src_dict)
        object_ = TradeSessionWorkspaceObject(d.pop("object"))

        session = TradeSessionDetailed.from_dict(d.pop("session"))

        my_role = SessionParticipantRole(d.pop("my_role"))

        participants = SessionParticipants.from_dict(d.pop("participants"))

        private_chats = []
        _private_chats = d.pop("private_chats")
        for private_chats_item_data in _private_chats:
            private_chats_item = SessionPrivateChatSummary.from_dict(private_chats_item_data)

            private_chats.append(private_chats_item)

        plan_items = []
        _plan_items = d.pop("plan_items")
        for plan_items_item_data in _plan_items:
            plan_items_item = PlanItem.from_dict(plan_items_item_data)

            plan_items.append(plan_items_item)

        shared_message_count = d.pop("shared_message_count")

        trade_session_workspace = cls(
            object_=object_,
            session=session,
            my_role=my_role,
            participants=participants,
            private_chats=private_chats,
            plan_items=plan_items,
            shared_message_count=shared_message_count,
        )

        trade_session_workspace.additional_properties = d
        return trade_session_workspace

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
