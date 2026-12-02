from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define

from ..models.agent_connection_requirement_owner import AgentConnectionRequirementOwner
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.direct_runtime_binding import DirectRuntimeBinding


T = TypeVar("T", bound="AgentConnectionRequirement")


@_attrs_define
class AgentConnectionRequirement:
    """
    Attributes:
        key (str):
        connector (str):
        owner (AgentConnectionRequirementOwner):
        capabilities (list[str]):
        runtime (DirectRuntimeBinding | Unset):
    """

    key: str
    connector: str
    owner: AgentConnectionRequirementOwner
    capabilities: list[str]
    runtime: DirectRuntimeBinding | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        connector = self.connector

        owner = self.owner.value

        capabilities = self.capabilities

        runtime: dict[str, Any] | Unset = UNSET
        if not isinstance(self.runtime, Unset):
            runtime = self.runtime.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "connector": connector,
                "owner": owner,
                "capabilities": capabilities,
            }
        )
        if runtime is not UNSET:
            field_dict["runtime"] = runtime

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.direct_runtime_binding import DirectRuntimeBinding  # noqa: PLC0415

        d = dict(src_dict)
        key = d.pop("key")

        connector = d.pop("connector")

        owner = AgentConnectionRequirementOwner(d.pop("owner"))

        capabilities = cast(list[str], d.pop("capabilities"))

        _runtime = d.pop("runtime", UNSET)
        runtime: DirectRuntimeBinding | Unset
        if isinstance(_runtime, Unset):
            runtime = UNSET
        else:
            runtime = DirectRuntimeBinding.from_dict(_runtime)

        agent_connection_requirement = cls(
            key=key,
            connector=connector,
            owner=owner,
            capabilities=capabilities,
            runtime=runtime,
        )

        return agent_connection_requirement
