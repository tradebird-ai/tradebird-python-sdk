from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.agent_operation_setting_approval import AgentOperationSettingApproval
from ..models.agent_operation_setting_effect import AgentOperationSettingEffect
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_approval_target import AgentApprovalTarget


T = TypeVar("T", bound="AgentOperationSetting")


@_attrs_define
class AgentOperationSetting:
    """
    Attributes:
        key (str):
        enabled (bool):
        approval (AgentOperationSettingApproval):
        connections (list[str]):
        approval_target (AgentApprovalTarget | Unset):
        effect (AgentOperationSettingEffect | Unset): Policy reads may execute without human approval. Omitted or write
            effects require exact human approval.
    """

    key: str
    enabled: bool
    approval: AgentOperationSettingApproval
    connections: list[str]
    approval_target: AgentApprovalTarget | Unset = UNSET
    effect: AgentOperationSettingEffect | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        enabled = self.enabled

        approval = self.approval.value

        connections = self.connections

        approval_target: dict[str, Any] | Unset = UNSET
        if not isinstance(self.approval_target, Unset):
            approval_target = self.approval_target.to_dict()

        effect: str | Unset = UNSET
        if not isinstance(self.effect, Unset):
            effect = self.effect.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "enabled": enabled,
                "approval": approval,
                "connections": connections,
            }
        )
        if approval_target is not UNSET:
            field_dict["approval_target"] = approval_target
        if effect is not UNSET:
            field_dict["effect"] = effect

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_approval_target import AgentApprovalTarget  # noqa: PLC0415

        d = dict(src_dict)
        key = d.pop("key")

        enabled = d.pop("enabled")

        approval = AgentOperationSettingApproval(d.pop("approval"))

        connections = cast(list[str], d.pop("connections"))

        _approval_target = d.pop("approval_target", UNSET)
        approval_target: AgentApprovalTarget | Unset
        if isinstance(_approval_target, Unset):
            approval_target = UNSET
        else:
            approval_target = AgentApprovalTarget.from_dict(_approval_target)

        _effect = d.pop("effect", UNSET)
        effect: AgentOperationSettingEffect | Unset
        if isinstance(_effect, Unset):
            effect = UNSET
        else:
            effect = AgentOperationSettingEffect(_effect)

        agent_operation_setting = cls(
            key=key,
            enabled=enabled,
            approval=approval,
            connections=connections,
            approval_target=approval_target,
            effect=effect,
        )

        return agent_operation_setting
