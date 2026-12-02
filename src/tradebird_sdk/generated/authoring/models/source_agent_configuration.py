from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.source_agent_configuration_schema_version import SourceAgentConfigurationSchemaVersion
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_connection_requirement import AgentConnectionRequirement
    from ..models.agent_knowledge_binding import AgentKnowledgeBinding
    from ..models.agent_model import AgentModel
    from ..models.agent_operation_setting import AgentOperationSetting
    from ..models.agent_policy import AgentPolicy
    from ..models.agent_skill import AgentSkill


T = TypeVar("T", bound="SourceAgentConfiguration")


@_attrs_define
class SourceAgentConfiguration:
    """Declarative source configuration, not a published or runtime-inspected definition. Runtime readiness is established
    by isolated build inspection.

        Attributes:
            name (str):
            schema_version (SourceAgentConfigurationSchemaVersion):
            instructions (str):
            model (AgentModel):
            description (str | Unset):
            skills (list[AgentSkill] | Unset):
            knowledge (list[AgentKnowledgeBinding] | Unset):
            connections (list[AgentConnectionRequirement] | Unset):
            operations (list[AgentOperationSetting] | Unset):
            policy (AgentPolicy | Unset):
    """

    name: str
    schema_version: SourceAgentConfigurationSchemaVersion
    instructions: str
    model: AgentModel
    description: str | Unset = UNSET
    skills: list[AgentSkill] | Unset = UNSET
    knowledge: list[AgentKnowledgeBinding] | Unset = UNSET
    connections: list[AgentConnectionRequirement] | Unset = UNSET
    operations: list[AgentOperationSetting] | Unset = UNSET
    policy: AgentPolicy | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        schema_version = self.schema_version.value

        instructions = self.instructions

        model = self.model.to_dict()

        description = self.description

        skills: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.skills, Unset):
            skills = []
            for skills_item_data in self.skills:
                skills_item = skills_item_data.to_dict()
                skills.append(skills_item)

        knowledge: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.knowledge, Unset):
            knowledge = []
            for knowledge_item_data in self.knowledge:
                knowledge_item = knowledge_item_data.to_dict()
                knowledge.append(knowledge_item)

        connections: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.connections, Unset):
            connections = []
            for connections_item_data in self.connections:
                connections_item = connections_item_data.to_dict()
                connections.append(connections_item)

        operations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.operations, Unset):
            operations = []
            for operations_item_data in self.operations:
                operations_item = operations_item_data.to_dict()
                operations.append(operations_item)

        policy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.policy, Unset):
            policy = self.policy.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "schema_version": schema_version,
                "instructions": instructions,
                "model": model,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if skills is not UNSET:
            field_dict["skills"] = skills
        if knowledge is not UNSET:
            field_dict["knowledge"] = knowledge
        if connections is not UNSET:
            field_dict["connections"] = connections
        if operations is not UNSET:
            field_dict["operations"] = operations
        if policy is not UNSET:
            field_dict["policy"] = policy

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_connection_requirement import (
            AgentConnectionRequirement,  # noqa: PLC0415
        )
        from ..models.agent_knowledge_binding import AgentKnowledgeBinding  # noqa: PLC0415
        from ..models.agent_model import AgentModel  # noqa: PLC0415
        from ..models.agent_operation_setting import AgentOperationSetting  # noqa: PLC0415
        from ..models.agent_policy import AgentPolicy  # noqa: PLC0415
        from ..models.agent_skill import AgentSkill  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        schema_version = SourceAgentConfigurationSchemaVersion(d.pop("schema_version"))

        instructions = d.pop("instructions")

        model = AgentModel.from_dict(d.pop("model"))

        description = d.pop("description", UNSET)

        _skills = d.pop("skills", UNSET)
        skills: list[AgentSkill] | Unset = UNSET
        if _skills is not UNSET:
            skills = []
            for skills_item_data in _skills:
                skills_item = AgentSkill.from_dict(skills_item_data)

                skills.append(skills_item)

        _knowledge = d.pop("knowledge", UNSET)
        knowledge: list[AgentKnowledgeBinding] | Unset = UNSET
        if _knowledge is not UNSET:
            knowledge = []
            for knowledge_item_data in _knowledge:
                knowledge_item = AgentKnowledgeBinding.from_dict(knowledge_item_data)

                knowledge.append(knowledge_item)

        _connections = d.pop("connections", UNSET)
        connections: list[AgentConnectionRequirement] | Unset = UNSET
        if _connections is not UNSET:
            connections = []
            for connections_item_data in _connections:
                connections_item = AgentConnectionRequirement.from_dict(connections_item_data)

                connections.append(connections_item)

        _operations = d.pop("operations", UNSET)
        operations: list[AgentOperationSetting] | Unset = UNSET
        if _operations is not UNSET:
            operations = []
            for operations_item_data in _operations:
                operations_item = AgentOperationSetting.from_dict(operations_item_data)

                operations.append(operations_item)

        _policy = d.pop("policy", UNSET)
        policy: AgentPolicy | Unset
        if isinstance(_policy, Unset):
            policy = UNSET
        else:
            policy = AgentPolicy.from_dict(_policy)

        source_agent_configuration = cls(
            name=name,
            schema_version=schema_version,
            instructions=instructions,
            model=model,
            description=description,
            skills=skills,
            knowledge=knowledge,
            connections=connections,
            operations=operations,
            policy=policy,
        )

        return source_agent_configuration
