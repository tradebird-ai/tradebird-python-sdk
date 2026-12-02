from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define

from ..models.workspace_action_kind import WorkspaceActionKind
from ..models.workspace_language import WorkspaceLanguage
from ..types import UNSET, Unset

T = TypeVar("T", bound="WorkspaceAction")


@_attrs_define
class WorkspaceAction:
    """
    Attributes:
        kind (WorkspaceActionKind):
        key (str):
        document_id (UUID | Unset):
        work_id (UUID | Unset):
        requirements (list[str] | Unset):
        script (str | Unset):
        language (WorkspaceLanguage | Unset): Interpreter for source code. Omitted language on older run requests means
            shell.
        timeout_seconds (int | Unset): Run actions only. Defaults to 120 seconds; includes time to save output.
        file_id (UUID | Unset):
        name (str | Unset):
        names (list[str] | Unset):
    """

    kind: WorkspaceActionKind
    key: str
    document_id: UUID | Unset = UNSET
    work_id: UUID | Unset = UNSET
    requirements: list[str] | Unset = UNSET
    script: str | Unset = UNSET
    language: WorkspaceLanguage | Unset = UNSET
    timeout_seconds: int | Unset = UNSET
    file_id: UUID | Unset = UNSET
    name: str | Unset = UNSET
    names: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        kind = self.kind.value

        key = self.key

        document_id: str | Unset = UNSET
        if not isinstance(self.document_id, Unset):
            document_id = str(self.document_id)

        work_id: str | Unset = UNSET
        if not isinstance(self.work_id, Unset):
            work_id = str(self.work_id)

        requirements: list[str] | Unset = UNSET
        if not isinstance(self.requirements, Unset):
            requirements = self.requirements

        script = self.script

        language: str | Unset = UNSET
        if not isinstance(self.language, Unset):
            language = self.language.value

        timeout_seconds = self.timeout_seconds

        file_id: str | Unset = UNSET
        if not isinstance(self.file_id, Unset):
            file_id = str(self.file_id)

        name = self.name

        names: list[str] | Unset = UNSET
        if not isinstance(self.names, Unset):
            names = self.names

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "kind": kind,
                "key": key,
            }
        )
        if document_id is not UNSET:
            field_dict["document_id"] = document_id
        if work_id is not UNSET:
            field_dict["work_id"] = work_id
        if requirements is not UNSET:
            field_dict["requirements"] = requirements
        if script is not UNSET:
            field_dict["script"] = script
        if language is not UNSET:
            field_dict["language"] = language
        if timeout_seconds is not UNSET:
            field_dict["timeout_seconds"] = timeout_seconds
        if file_id is not UNSET:
            field_dict["file_id"] = file_id
        if name is not UNSET:
            field_dict["name"] = name
        if names is not UNSET:
            field_dict["names"] = names

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = WorkspaceActionKind(d.pop("kind"))

        key = d.pop("key")

        _document_id = d.pop("document_id", UNSET)
        document_id: UUID | Unset
        if isinstance(_document_id, Unset):
            document_id = UNSET
        else:
            document_id = UUID(_document_id)

        _work_id = d.pop("work_id", UNSET)
        work_id: UUID | Unset
        if isinstance(_work_id, Unset):
            work_id = UNSET
        else:
            work_id = UUID(_work_id)

        requirements = cast(list[str], d.pop("requirements", UNSET))

        script = d.pop("script", UNSET)

        _language = d.pop("language", UNSET)
        language: WorkspaceLanguage | Unset
        if isinstance(_language, Unset):
            language = UNSET
        else:
            language = WorkspaceLanguage(_language)

        timeout_seconds = d.pop("timeout_seconds", UNSET)

        _file_id = d.pop("file_id", UNSET)
        file_id: UUID | Unset
        if isinstance(_file_id, Unset):
            file_id = UNSET
        else:
            file_id = UUID(_file_id)

        name = d.pop("name", UNSET)

        names = cast(list[str], d.pop("names", UNSET))

        workspace_action = cls(
            kind=kind,
            key=key,
            document_id=document_id,
            work_id=work_id,
            requirements=requirements,
            script=script,
            language=language,
            timeout_seconds=timeout_seconds,
            file_id=file_id,
            name=name,
            names=names,
        )

        return workspace_action
