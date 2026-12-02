from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..models.work_command_status import WorkCommandStatus
from ..models.workspace_language import WorkspaceLanguage
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.work_command_result import WorkCommandResult


T = TypeVar("T", bound="WorkCommand")


@_attrs_define
class WorkCommand:
    """
    Attributes:
        id (UUID):
        attempt_id (UUID):
        key (str):
        script (str):
        image (str):
        status (WorkCommandStatus):
        created_at (datetime.datetime):
        code (str | Unset): Exact source code for a standard workspace_run receipt, without its internal tool envelope.
            Available on command listing; absent for other command types.
        language (WorkspaceLanguage | Unset): Interpreter for source code. Omitted language on older run requests means
            shell.
        result (WorkCommandResult | Unset):
    """

    id: UUID
    attempt_id: UUID
    key: str
    script: str
    image: str
    status: WorkCommandStatus
    created_at: datetime.datetime
    code: str | Unset = UNSET
    language: WorkspaceLanguage | Unset = UNSET
    result: WorkCommandResult | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        attempt_id = str(self.attempt_id)

        key = self.key

        script = self.script

        image = self.image

        status = self.status.value

        created_at = self.created_at.isoformat()

        code = self.code

        language: str | Unset = UNSET
        if not isinstance(self.language, Unset):
            language = self.language.value

        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "attempt_id": attempt_id,
                "key": key,
                "script": script,
                "image": image,
                "status": status,
                "created_at": created_at,
            }
        )
        if code is not UNSET:
            field_dict["code"] = code
        if language is not UNSET:
            field_dict["language"] = language
        if result is not UNSET:
            field_dict["result"] = result

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.work_command_result import WorkCommandResult  # noqa: PLC0415

        d = dict(src_dict)
        id = UUID(d.pop("id"))

        attempt_id = UUID(d.pop("attempt_id"))

        key = d.pop("key")

        script = d.pop("script")

        image = d.pop("image")

        status = WorkCommandStatus(d.pop("status"))

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))

        code = d.pop("code", UNSET)

        _language = d.pop("language", UNSET)
        language: WorkspaceLanguage | Unset
        if isinstance(_language, Unset):
            language = UNSET
        else:
            language = WorkspaceLanguage(_language)

        _result = d.pop("result", UNSET)
        result: WorkCommandResult | Unset
        if isinstance(_result, Unset):
            result = UNSET
        else:
            result = WorkCommandResult.from_dict(_result)

        work_command = cls(
            id=id,
            attempt_id=attempt_id,
            key=key,
            script=script,
            image=image,
            status=status,
            created_at=created_at,
            code=code,
            language=language,
            result=result,
        )

        return work_command
