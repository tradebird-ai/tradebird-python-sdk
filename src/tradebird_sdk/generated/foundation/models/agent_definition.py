from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.agent_definition_schema_version import AgentDefinitionSchemaVersion
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_code_reference import AgentCodeReference
    from ..models.agent_connection_requirement import AgentConnectionRequirement
    from ..models.agent_knowledge_binding import AgentKnowledgeBinding
    from ..models.agent_model import AgentModel
    from ..models.agent_network_definition import AgentNetworkDefinition
    from ..models.agent_operation_setting import AgentOperationSetting
    from ..models.agent_policy import AgentPolicy
    from ..models.agent_skill import AgentSkill


T = TypeVar("T", bound="AgentDefinition")


@_attrs_define
class AgentDefinition:
    """Complete agent-owned configuration. Source bodies and credentials remain in their owning services. Publication
    replaces the whole definition.

        Attributes:
            schema_version (AgentDefinitionSchemaVersion):
            instructions (str):
            knowledge (list[AgentKnowledgeBinding]):
            operations (list[AgentOperationSetting]):
            connections (list[AgentConnectionRequirement]):
            policy (AgentPolicy):
            code (AgentCodeReference): Standard references Tradebird-maintained execution. Custom requires both an
                artifact_id verified by the hosting adapter and an entrypoint from that immutable manifest.
            model (AgentModel):
            name (str):
            network (AgentNetworkDefinition | Unset): Explicit reviewed network exports and sharing rules on an agent
                revision. Omitted configuration leaves existing behavior unchanged. Source project files, private instructions
                and original documents are never exported implicitly.
            description (str | Unset): A concise, company-authored explanation of this agent's job. Display metadata, not
                additional permissions.
            skills (list[AgentSkill] | Unset):
    """

    schema_version: AgentDefinitionSchemaVersion
    instructions: str
    knowledge: list[AgentKnowledgeBinding]
    operations: list[AgentOperationSetting]
    connections: list[AgentConnectionRequirement]
    policy: AgentPolicy
    code: AgentCodeReference
    model: AgentModel
    name: str
    network: AgentNetworkDefinition | Unset = UNSET
    description: str | Unset = UNSET
    skills: list[AgentSkill] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        schema_version = self.schema_version.value

        instructions = self.instructions

        knowledge = []
        for knowledge_item_data in self.knowledge:
            knowledge_item = knowledge_item_data.to_dict()
            knowledge.append(knowledge_item)

        operations = []
        for operations_item_data in self.operations:
            operations_item = operations_item_data.to_dict()
            operations.append(operations_item)

        connections = []
        for connections_item_data in self.connections:
            connections_item = connections_item_data.to_dict()
            connections.append(connections_item)

        policy = self.policy.to_dict()

        code = self.code.to_dict()

        model = self.model.to_dict()

        name = self.name

        network: dict[str, Any] | Unset = UNSET
        if not isinstance(self.network, Unset):
            network = self.network.to_dict()

        description = self.description

        skills: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.skills, Unset):
            skills = []
            for skills_item_data in self.skills:
                skills_item = skills_item_data.to_dict()
                skills.append(skills_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "schema_version": schema_version,
                "instructions": instructions,
                "knowledge": knowledge,
                "operations": operations,
                "connections": connections,
                "policy": policy,
                "code": code,
                "model": model,
                "name": name,
            }
        )
        if network is not UNSET:
            field_dict["network"] = network
        if description is not UNSET:
            field_dict["description"] = description
        if skills is not UNSET:
            field_dict["skills"] = skills

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_code_reference import AgentCodeReference  # noqa: PLC0415
        from ..models.agent_connection_requirement import (
            AgentConnectionRequirement,  # noqa: PLC0415
        )
        from ..models.agent_knowledge_binding import AgentKnowledgeBinding  # noqa: PLC0415
        from ..models.agent_model import AgentModel  # noqa: PLC0415
        from ..models.agent_network_definition import AgentNetworkDefinition  # noqa: PLC0415
        from ..models.agent_operation_setting import AgentOperationSetting  # noqa: PLC0415
        from ..models.agent_policy import AgentPolicy  # noqa: PLC0415
        from ..models.agent_skill import AgentSkill  # noqa: PLC0415

        d = dict(src_dict)
        schema_version = AgentDefinitionSchemaVersion(d.pop("schema_version"))

        instructions = d.pop("instructions")

        knowledge = []
        _knowledge = d.pop("knowledge")
        for knowledge_item_data in _knowledge:
            knowledge_item = AgentKnowledgeBinding.from_dict(knowledge_item_data)

            knowledge.append(knowledge_item)

        operations = []
        _operations = d.pop("operations")
        for operations_item_data in _operations:
            operations_item = AgentOperationSetting.from_dict(operations_item_data)

            operations.append(operations_item)

        connections = []
        _connections = d.pop("connections")
        for connections_item_data in _connections:
            connections_item = AgentConnectionRequirement.from_dict(connections_item_data)

            connections.append(connections_item)

        policy = AgentPolicy.from_dict(d.pop("policy"))

        code = AgentCodeReference.from_dict(d.pop("code"))

        model = AgentModel.from_dict(d.pop("model"))

        name = d.pop("name")

        _network = d.pop("network", UNSET)
        network: AgentNetworkDefinition | Unset
        if isinstance(_network, Unset):
            network = UNSET
        else:
            network = AgentNetworkDefinition.from_dict(_network)

        description = d.pop("description", UNSET)

        _skills = d.pop("skills", UNSET)
        skills: list[AgentSkill] | Unset = UNSET
        if _skills is not UNSET:
            skills = []
            for skills_item_data in _skills:
                skills_item = AgentSkill.from_dict(skills_item_data)

                skills.append(skills_item)

        agent_definition = cls(
            schema_version=schema_version,
            instructions=instructions,
            knowledge=knowledge,
            operations=operations,
            connections=connections,
            policy=policy,
            code=code,
            model=model,
            name=name,
            network=network,
            description=description,
            skills=skills,
        )

        return agent_definition
