from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_activation_binding import AgentActivationBinding
    from ..models.agent_checks import AgentChecks
    from ..models.agent_network_definition import AgentNetworkDefinition
    from ..models.agent_template import AgentTemplate
    from ..models.source_agent_configuration import SourceAgentConfiguration


T = TypeVar("T", bound="SourceAgentDefinition")


@_attrs_define
class SourceAgentDefinition:
    """
    Attributes:
        path (str):
        valid (bool):
        publication (AgentNetworkDefinition | Unset): Explicit reviewed network exports and sharing rules on an agent
            revision. Omitted configuration leaves existing behavior unchanged. Source project files, private instructions
            and original documents are never exported implicitly.
        checks (AgentChecks | Unset):
        template (AgentTemplate | Unset):
        bindings (list[AgentActivationBinding] | Unset):
        definition (SourceAgentConfiguration | Unset): Declarative source configuration, not a published or runtime-
            inspected definition. Runtime readiness is established by isolated build inspection.
    """

    path: str
    valid: bool
    publication: AgentNetworkDefinition | Unset = UNSET
    checks: AgentChecks | Unset = UNSET
    template: AgentTemplate | Unset = UNSET
    bindings: list[AgentActivationBinding] | Unset = UNSET
    definition: SourceAgentConfiguration | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        path = self.path

        valid = self.valid

        publication: dict[str, Any] | Unset = UNSET
        if not isinstance(self.publication, Unset):
            publication = self.publication.to_dict()

        checks: dict[str, Any] | Unset = UNSET
        if not isinstance(self.checks, Unset):
            checks = self.checks.to_dict()

        template: dict[str, Any] | Unset = UNSET
        if not isinstance(self.template, Unset):
            template = self.template.to_dict()

        bindings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.bindings, Unset):
            bindings = []
            for bindings_item_data in self.bindings:
                bindings_item = bindings_item_data.to_dict()
                bindings.append(bindings_item)

        definition: dict[str, Any] | Unset = UNSET
        if not isinstance(self.definition, Unset):
            definition = self.definition.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "path": path,
                "valid": valid,
            }
        )
        if publication is not UNSET:
            field_dict["publication"] = publication
        if checks is not UNSET:
            field_dict["checks"] = checks
        if template is not UNSET:
            field_dict["template"] = template
        if bindings is not UNSET:
            field_dict["bindings"] = bindings
        if definition is not UNSET:
            field_dict["definition"] = definition

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_activation_binding import AgentActivationBinding  # noqa: PLC0415
        from ..models.agent_checks import AgentChecks  # noqa: PLC0415
        from ..models.agent_network_definition import AgentNetworkDefinition  # noqa: PLC0415
        from ..models.agent_template import AgentTemplate  # noqa: PLC0415
        from ..models.source_agent_configuration import SourceAgentConfiguration  # noqa: PLC0415

        d = dict(src_dict)
        path = d.pop("path")

        valid = d.pop("valid")

        _publication = d.pop("publication", UNSET)
        publication: AgentNetworkDefinition | Unset
        if isinstance(_publication, Unset):
            publication = UNSET
        else:
            publication = AgentNetworkDefinition.from_dict(_publication)

        _checks = d.pop("checks", UNSET)
        checks: AgentChecks | Unset
        if isinstance(_checks, Unset):
            checks = UNSET
        else:
            checks = AgentChecks.from_dict(_checks)

        _template = d.pop("template", UNSET)
        template: AgentTemplate | Unset
        if isinstance(_template, Unset):
            template = UNSET
        else:
            template = AgentTemplate.from_dict(_template)

        _bindings = d.pop("bindings", UNSET)
        bindings: list[AgentActivationBinding] | Unset = UNSET
        if _bindings is not UNSET:
            bindings = []
            for bindings_item_data in _bindings:
                bindings_item = AgentActivationBinding.from_dict(bindings_item_data)

                bindings.append(bindings_item)

        _definition = d.pop("definition", UNSET)
        definition: SourceAgentConfiguration | Unset
        if isinstance(_definition, Unset):
            definition = UNSET
        else:
            definition = SourceAgentConfiguration.from_dict(_definition)

        source_agent_definition = cls(
            path=path,
            valid=valid,
            publication=publication,
            checks=checks,
            template=template,
            bindings=bindings,
            definition=definition,
        )

        return source_agent_definition
