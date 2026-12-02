from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.buying_space_workspace_object import BuyingSpaceWorkspaceObject
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.buying_space_context import BuyingSpaceContext
    from ..models.buying_space_seller import BuyingSpaceSeller
    from ..models.buying_space_seller_comparison import BuyingSpaceSellerComparison
    from ..models.buying_space_with_sessions import BuyingSpaceWithSessions
    from ..models.knowledge import Knowledge
    from ..models.plan_item import PlanItem
    from ..models.trade_session import TradeSession


T = TypeVar("T", bound="BuyingSpaceWorkspace")


@_attrs_define
class BuyingSpaceWorkspace:
    """
    Attributes:
        object_ (BuyingSpaceWorkspaceObject):
        buying_space (BuyingSpaceWithSessions):
        context (BuyingSpaceContext):
        plan (list[PlanItem]): Current shared Plan for this buying space.
        sellers (list[BuyingSpaceSeller]):
        sessions (list[TradeSession]):
        knowledge (list[Knowledge]):
        seller_comparison (BuyingSpaceSellerComparison | Unset):
        latest_direct_buy_recommendation_knowledge_id (None | Unset | UUID):
    """

    object_: BuyingSpaceWorkspaceObject
    buying_space: BuyingSpaceWithSessions
    context: BuyingSpaceContext
    plan: list[PlanItem]
    sellers: list[BuyingSpaceSeller]
    sessions: list[TradeSession]
    knowledge: list[Knowledge]
    seller_comparison: BuyingSpaceSellerComparison | Unset = UNSET
    latest_direct_buy_recommendation_knowledge_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        object_ = self.object_.value

        buying_space = self.buying_space.to_dict()

        context = self.context.to_dict()

        plan = []
        for plan_item_data in self.plan:
            plan_item = plan_item_data.to_dict()
            plan.append(plan_item)

        sellers = []
        for sellers_item_data in self.sellers:
            sellers_item = sellers_item_data.to_dict()
            sellers.append(sellers_item)

        sessions = []
        for sessions_item_data in self.sessions:
            sessions_item = sessions_item_data.to_dict()
            sessions.append(sessions_item)

        knowledge = []
        for knowledge_item_data in self.knowledge:
            knowledge_item = knowledge_item_data.to_dict()
            knowledge.append(knowledge_item)

        seller_comparison: dict[str, Any] | Unset = UNSET
        if not isinstance(self.seller_comparison, Unset):
            seller_comparison = self.seller_comparison.to_dict()

        latest_direct_buy_recommendation_knowledge_id: None | str | Unset
        if isinstance(self.latest_direct_buy_recommendation_knowledge_id, Unset):
            latest_direct_buy_recommendation_knowledge_id = UNSET
        elif isinstance(self.latest_direct_buy_recommendation_knowledge_id, UUID):
            latest_direct_buy_recommendation_knowledge_id = str(
                self.latest_direct_buy_recommendation_knowledge_id
            )
        else:
            latest_direct_buy_recommendation_knowledge_id = (
                self.latest_direct_buy_recommendation_knowledge_id
            )

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "object": object_,
                "buying_space": buying_space,
                "context": context,
                "plan": plan,
                "sellers": sellers,
                "sessions": sessions,
                "knowledge": knowledge,
            }
        )
        if seller_comparison is not UNSET:
            field_dict["seller_comparison"] = seller_comparison
        if latest_direct_buy_recommendation_knowledge_id is not UNSET:
            field_dict["latest_direct_buy_recommendation_knowledge_id"] = (
                latest_direct_buy_recommendation_knowledge_id
            )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.buying_space_context import BuyingSpaceContext  # noqa: PLC0415
        from ..models.buying_space_seller import BuyingSpaceSeller  # noqa: PLC0415
        from ..models.buying_space_seller_comparison import (
            BuyingSpaceSellerComparison,  # noqa: PLC0415
        )
        from ..models.buying_space_with_sessions import BuyingSpaceWithSessions  # noqa: PLC0415
        from ..models.knowledge import Knowledge  # noqa: PLC0415
        from ..models.plan_item import PlanItem  # noqa: PLC0415
        from ..models.trade_session import TradeSession  # noqa: PLC0415

        d = dict(src_dict)
        object_ = BuyingSpaceWorkspaceObject(d.pop("object"))

        buying_space = BuyingSpaceWithSessions.from_dict(d.pop("buying_space"))

        context = BuyingSpaceContext.from_dict(d.pop("context"))

        plan = []
        _plan = d.pop("plan")
        for plan_item_data in _plan:
            plan_item = PlanItem.from_dict(plan_item_data)

            plan.append(plan_item)

        sellers = []
        _sellers = d.pop("sellers")
        for sellers_item_data in _sellers:
            sellers_item = BuyingSpaceSeller.from_dict(sellers_item_data)

            sellers.append(sellers_item)

        sessions = []
        _sessions = d.pop("sessions")
        for sessions_item_data in _sessions:
            sessions_item = TradeSession.from_dict(sessions_item_data)

            sessions.append(sessions_item)

        knowledge = []
        _knowledge = d.pop("knowledge")
        for knowledge_item_data in _knowledge:
            knowledge_item = Knowledge.from_dict(knowledge_item_data)

            knowledge.append(knowledge_item)

        _seller_comparison = d.pop("seller_comparison", UNSET)
        seller_comparison: BuyingSpaceSellerComparison | Unset
        if isinstance(_seller_comparison, Unset):
            seller_comparison = UNSET
        else:
            seller_comparison = BuyingSpaceSellerComparison.from_dict(_seller_comparison)

        def _parse_latest_direct_buy_recommendation_knowledge_id(
            data: object,
        ) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                latest_direct_buy_recommendation_knowledge_id_type_0 = UUID(data)

                return latest_direct_buy_recommendation_knowledge_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        latest_direct_buy_recommendation_knowledge_id = (
            _parse_latest_direct_buy_recommendation_knowledge_id(
                d.pop("latest_direct_buy_recommendation_knowledge_id", UNSET)
            )
        )

        buying_space_workspace = cls(
            object_=object_,
            buying_space=buying_space,
            context=context,
            plan=plan,
            sellers=sellers,
            sessions=sessions,
            knowledge=knowledge,
            seller_comparison=seller_comparison,
            latest_direct_buy_recommendation_knowledge_id=latest_direct_buy_recommendation_knowledge_id,
        )

        buying_space_workspace.additional_properties = d
        return buying_space_workspace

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
