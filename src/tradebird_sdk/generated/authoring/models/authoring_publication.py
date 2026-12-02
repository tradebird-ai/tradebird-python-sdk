from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.authoring_publication_agent import AuthoringPublicationAgent


T = TypeVar("T", bound="AuthoringPublication")


@_attrs_define
class AuthoringPublication:
    """
    Attributes:
        build_id (UUID):
        image_digest (str):
        agents (list[AuthoringPublicationAgent]):
    """

    build_id: UUID
    image_digest: str
    agents: list[AuthoringPublicationAgent]

    def to_dict(self) -> dict[str, Any]:
        build_id = str(self.build_id)

        image_digest = self.image_digest

        agents = []
        for agents_item_data in self.agents:
            agents_item = agents_item_data.to_dict()
            agents.append(agents_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "build_id": build_id,
                "image_digest": image_digest,
                "agents": agents,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.authoring_publication_agent import AuthoringPublicationAgent  # noqa: PLC0415

        d = dict(src_dict)
        build_id = UUID(d.pop("build_id"))

        image_digest = d.pop("image_digest")

        agents = []
        _agents = d.pop("agents")
        for agents_item_data in _agents:
            agents_item = AuthoringPublicationAgent.from_dict(agents_item_data)

            agents.append(agents_item)

        authoring_publication = cls(
            build_id=build_id,
            image_digest=image_digest,
            agents=agents,
        )

        return authoring_publication
