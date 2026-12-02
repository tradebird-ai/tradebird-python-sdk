from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_activation_binding import AgentActivationBinding
    from ..models.source_agent_configuration import SourceAgentConfiguration


T = TypeVar("T", bound="SaveAgentConfiguration")


@_attrs_define
class SaveAgentConfiguration:
    """
    Attributes:
        path (str):
        base_snapshot_id (UUID):
        editor_session_id (UUID):
        editor_generation (int):
        configuration (SourceAgentConfiguration): Declarative source configuration, not a published or runtime-inspected
            definition. Runtime readiness is established by isolated build inspection.
        bindings (list[AgentActivationBinding] | Unset):
    """

    path: str
    base_snapshot_id: UUID
    editor_session_id: UUID
    editor_generation: int
    configuration: SourceAgentConfiguration
    bindings: list[AgentActivationBinding] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        path = self.path

        base_snapshot_id = str(self.base_snapshot_id)

        editor_session_id = str(self.editor_session_id)

        editor_generation = self.editor_generation

        configuration = self.configuration.to_dict()

        bindings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.bindings, Unset):
            bindings = []
            for bindings_item_data in self.bindings:
                bindings_item = bindings_item_data.to_dict()
                bindings.append(bindings_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "path": path,
                "base_snapshot_id": base_snapshot_id,
                "editor_session_id": editor_session_id,
                "editor_generation": editor_generation,
                "configuration": configuration,
            }
        )
        if bindings is not UNSET:
            field_dict["bindings"] = bindings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_activation_binding import AgentActivationBinding  # noqa: PLC0415
        from ..models.source_agent_configuration import SourceAgentConfiguration  # noqa: PLC0415

        d = dict(src_dict)
        path = d.pop("path")

        base_snapshot_id = UUID(d.pop("base_snapshot_id"))

        editor_session_id = UUID(d.pop("editor_session_id"))

        editor_generation = d.pop("editor_generation")

        configuration = SourceAgentConfiguration.from_dict(d.pop("configuration"))

        _bindings = d.pop("bindings", UNSET)
        bindings: list[AgentActivationBinding] | Unset = UNSET
        if _bindings is not UNSET:
            bindings = []
            for bindings_item_data in _bindings:
                bindings_item = AgentActivationBinding.from_dict(bindings_item_data)

                bindings.append(bindings_item)

        save_agent_configuration = cls(
            path=path,
            base_snapshot_id=base_snapshot_id,
            editor_session_id=editor_session_id,
            editor_generation=editor_generation,
            configuration=configuration,
            bindings=bindings,
        )

        return save_agent_configuration
