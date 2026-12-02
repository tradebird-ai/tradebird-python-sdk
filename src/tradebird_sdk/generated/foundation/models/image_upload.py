from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.image_upload_state import ImageUploadState
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.agent_code_artifact import AgentCodeArtifact


T = TypeVar("T", bound="ImageUpload")


@_attrs_define
class ImageUpload:
    """
    Attributes:
        id (UUID):
        repository (str):
        state (ImageUploadState):
        expires_at (datetime.datetime):
        artifact (AgentCodeArtifact | Unset):
        failure_code (str | Unset):
    """

    id: UUID
    repository: str
    state: ImageUploadState
    expires_at: datetime.datetime
    artifact: AgentCodeArtifact | Unset = UNSET
    failure_code: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        repository = self.repository

        state = self.state.value

        expires_at = self.expires_at.isoformat()

        artifact: dict[str, Any] | Unset = UNSET
        if not isinstance(self.artifact, Unset):
            artifact = self.artifact.to_dict()

        failure_code = self.failure_code

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "repository": repository,
                "state": state,
                "expires_at": expires_at,
            }
        )
        if artifact is not UNSET:
            field_dict["artifact"] = artifact
        if failure_code is not UNSET:
            field_dict["failure_code"] = failure_code

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_code_artifact import AgentCodeArtifact  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        repository = d.pop("repository")

        state = ImageUploadState(d.pop("state"))

        expires_at = datetime.datetime.fromisoformat(d.pop("expires_at"))

        _artifact = d.pop("artifact", UNSET)
        artifact: AgentCodeArtifact | Unset
        if isinstance(_artifact, Unset):
            artifact = UNSET
        else:
            artifact = AgentCodeArtifact.from_dict(_artifact)

        failure_code = d.pop("failure_code", UNSET)

        image_upload = cls(
            id=id,
            repository=repository,
            state=state,
            expires_at=expires_at,
            artifact=artifact,
            failure_code=failure_code,
        )

        return image_upload
