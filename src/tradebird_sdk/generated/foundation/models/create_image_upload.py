from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.image_upload_agent import ImageUploadAgent
    from ..models.register_private_code import RegisterPrivateCode


T = TypeVar("T", bound="CreateImageUpload")


@_attrs_define
class CreateImageUpload:
    """
    Attributes:
        manifest (RegisterPrivateCode):
        agents (list[ImageUploadAgent]):
        local_image_id (str):
    """

    manifest: RegisterPrivateCode
    agents: list[ImageUploadAgent]
    local_image_id: str

    def to_dict(self) -> dict[str, Any]:
        manifest = self.manifest.to_dict()

        agents = []
        for agents_item_data in self.agents:
            agents_item = agents_item_data.to_dict()
            agents.append(agents_item)

        local_image_id = self.local_image_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "manifest": manifest,
                "agents": agents,
                "local_image_id": local_image_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.image_upload_agent import ImageUploadAgent  # noqa: PLC0415
        from ..models.register_private_code import RegisterPrivateCode  # noqa: PLC0415

        d = dict(src_dict)
        manifest = RegisterPrivateCode.from_dict(d.pop("manifest"))

        agents = []
        _agents = d.pop("agents")
        for agents_item_data in _agents:
            agents_item = ImageUploadAgent.from_dict(agents_item_data)

            agents.append(agents_item)

        local_image_id = d.pop("local_image_id")

        create_image_upload = cls(
            manifest=manifest,
            agents=agents,
            local_image_id=local_image_id,
        )

        return create_image_upload
