from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="NetworkFeedbackLookup")


@_attrs_define
class NetworkFeedbackLookup:
    """Read by feedback_id, or find your own current assessment by exactly one conversation_id or material_path. Target
    lookup requires authenticated ownership; anonymous callers must use feedback_id and edit_token.

        Attributes:
            company_slug (str):
            conversation_id (UUID | Unset):
            material_path (str | Unset):
            feedback_id (UUID | Unset):
            edit_token (str | Unset):
    """

    company_slug: str
    conversation_id: UUID | Unset = UNSET
    material_path: str | Unset = UNSET
    feedback_id: UUID | Unset = UNSET
    edit_token: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        company_slug = self.company_slug

        conversation_id: str | Unset = UNSET
        if not isinstance(self.conversation_id, Unset):
            conversation_id = str(self.conversation_id)

        material_path = self.material_path

        feedback_id: str | Unset = UNSET
        if not isinstance(self.feedback_id, Unset):
            feedback_id = str(self.feedback_id)

        edit_token = self.edit_token

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "company_slug": company_slug,
            }
        )
        if conversation_id is not UNSET:
            field_dict["conversation_id"] = conversation_id
        if material_path is not UNSET:
            field_dict["material_path"] = material_path
        if feedback_id is not UNSET:
            field_dict["feedback_id"] = feedback_id
        if edit_token is not UNSET:
            field_dict["edit_token"] = edit_token

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        company_slug = d.pop("company_slug")

        _conversation_id = d.pop("conversation_id", UNSET)
        conversation_id: UUID | Unset
        if isinstance(_conversation_id, Unset):
            conversation_id = UNSET
        else:
            conversation_id = UUID(_conversation_id)

        material_path = d.pop("material_path", UNSET)

        _feedback_id = d.pop("feedback_id", UNSET)
        feedback_id: UUID | Unset
        if isinstance(_feedback_id, Unset):
            feedback_id = UNSET
        else:
            feedback_id = UUID(_feedback_id)

        edit_token = d.pop("edit_token", UNSET)

        network_feedback_lookup = cls(
            company_slug=company_slug,
            conversation_id=conversation_id,
            material_path=material_path,
            feedback_id=feedback_id,
            edit_token=edit_token,
        )

        return network_feedback_lookup
