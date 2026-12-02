from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..models.runner_code_execution import RunnerCodeExecution

if TYPE_CHECKING:
    from ..models.code_entry import CodeEntry


T = TypeVar("T", bound="RunnerCode")


@_attrs_define
class RunnerCode:
    """
    Attributes:
        id (str):
        digest (str):
        execution (RunnerCodeExecution):
        entries (list[CodeEntry]):
    """

    id: str
    digest: str
    execution: RunnerCodeExecution
    entries: list[CodeEntry]

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        digest = self.digest

        execution = self.execution.value

        entries = []
        for entries_item_data in self.entries:
            entries_item = entries_item_data.to_dict()
            entries.append(entries_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "digest": digest,
                "execution": execution,
                "entries": entries,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.code_entry import CodeEntry  # noqa: PLC0415

        d = dict(src_dict)
        id = d.pop("id")

        digest = d.pop("digest")

        execution = RunnerCodeExecution(d.pop("execution"))

        entries = []
        _entries = d.pop("entries")
        for entries_item_data in _entries:
            entries_item = CodeEntry.from_dict(entries_item_data)

            entries.append(entries_item)

        runner_code = cls(
            id=id,
            digest=digest,
            execution=execution,
            entries=entries,
        )

        return runner_code
