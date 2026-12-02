from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.access_subject import AccessSubject
from ..models.resource_access_level import ResourceAccessLevel
from ..types import UNSET, Unset

T = TypeVar("T", bound="ResourceGrant")


@_attrs_define
class ResourceGrant:
    """
    Attributes:
        subject (AccessSubject):
        level (ResourceAccessLevel):
        subject_id (UUID | Unset):
    """

    subject: AccessSubject
    level: ResourceAccessLevel
    subject_id: UUID | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        subject = self.subject.value

        level = self.level.value

        subject_id: str | Unset = UNSET
        if not isinstance(self.subject_id, Unset):
            subject_id = str(self.subject_id)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "subject": subject,
                "level": level,
            }
        )
        if subject_id is not UNSET:
            field_dict["subject_id"] = subject_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        subject = AccessSubject(d.pop("subject"))

        level = ResourceAccessLevel(d.pop("level"))

        _subject_id = d.pop("subject_id", UNSET)
        subject_id: UUID | Unset
        if isinstance(_subject_id, Unset):
            subject_id = UNSET
        else:
            subject_id = UUID(_subject_id)

        resource_grant = cls(
            subject=subject,
            level=level,
            subject_id=subject_id,
        )

        return resource_grant
