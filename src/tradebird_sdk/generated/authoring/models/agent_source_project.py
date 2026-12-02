from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.authoring_project import AuthoringProject


T = TypeVar("T", bound="AgentSourceProject")


@_attrs_define
class AgentSourceProject:
    """
    Attributes:
        project (AuthoringProject | Unset):
    """

    project: AuthoringProject | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        project: dict[str, Any] | Unset = UNSET
        if not isinstance(self.project, Unset):
            project = self.project.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if project is not UNSET:
            field_dict["project"] = project

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.authoring_project import AuthoringProject  # noqa: PLC0415

        d = dict(src_dict)
        _project = d.pop("project", UNSET)
        project: AuthoringProject | Unset
        if isinstance(_project, Unset):
            project = UNSET
        else:
            project = AuthoringProject.from_dict(_project)

        agent_source_project = cls(
            project=project,
        )

        return agent_source_project
