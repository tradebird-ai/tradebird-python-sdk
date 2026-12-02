from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.agent_activation_binding import AgentActivationBinding
    from ..models.agent_definition import AgentDefinition


T = TypeVar("T", bound="AgentCandidate")


@_attrs_define
class AgentCandidate:
    """
    Attributes:
        definition (AgentDefinition): Complete agent-owned configuration. Source bodies and credentials remain in their
            owning services. Publication replaces the whole definition.
        bindings (list[AgentActivationBinding]):
    """

    definition: AgentDefinition
    bindings: list[AgentActivationBinding]

    def to_dict(self) -> dict[str, Any]:
        definition = self.definition.to_dict()

        bindings = []
        for bindings_item_data in self.bindings:
            bindings_item = bindings_item_data.to_dict()
            bindings.append(bindings_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "definition": definition,
                "bindings": bindings,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_activation_binding import AgentActivationBinding  # noqa: PLC0415
        from ..models.agent_definition import AgentDefinition  # noqa: PLC0415

        d = dict(src_dict)
        definition = AgentDefinition.from_dict(d.pop("definition"))

        bindings = []
        _bindings = d.pop("bindings")
        for bindings_item_data in _bindings:
            bindings_item = AgentActivationBinding.from_dict(bindings_item_data)

            bindings.append(bindings_item)

        agent_candidate = cls(
            definition=definition,
            bindings=bindings,
        )

        return agent_candidate
