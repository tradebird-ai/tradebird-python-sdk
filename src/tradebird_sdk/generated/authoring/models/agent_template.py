from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.agent_template_id import AgentTemplateId
from ..models.agent_template_version import AgentTemplateVersion

T = TypeVar("T", bound="AgentTemplate")


@_attrs_define
class AgentTemplate:
    """
    Attributes:
        id (AgentTemplateId):
        version (AgentTemplateVersion):
    """

    id: AgentTemplateId
    version: AgentTemplateVersion

    def to_dict(self) -> dict[str, Any]:
        id = self.id.value

        version = self.version.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "version": version,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = AgentTemplateId(d.pop("id"))

        version = AgentTemplateVersion(d.pop("version"))

        agent_template = cls(
            id=id,
            version=version,
        )

        return agent_template
