from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.agent_activation_binding import AgentActivationBinding


T = TypeVar("T", bound="RestoreAgentRevision")


@_attrs_define
class RestoreAgentRevision:
    """
    Attributes:
        revision_id (UUID):
        bindings (list[AgentActivationBinding]):
    """

    revision_id: UUID
    bindings: list[AgentActivationBinding]

    def to_dict(self) -> dict[str, Any]:
        revision_id = str(self.revision_id)

        bindings = []
        for bindings_item_data in self.bindings:
            bindings_item = bindings_item_data.to_dict()
            bindings.append(bindings_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "revision_id": revision_id,
                "bindings": bindings,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_activation_binding import AgentActivationBinding  # noqa: PLC0415

        d = dict(src_dict)
        revision_id = UUID(d.pop("revision_id"))

        bindings = []
        _bindings = d.pop("bindings")
        for bindings_item_data in _bindings:
            bindings_item = AgentActivationBinding.from_dict(bindings_item_data)

            bindings.append(bindings_item)

        restore_agent_revision = cls(
            revision_id=revision_id,
            bindings=bindings,
        )

        return restore_agent_revision
