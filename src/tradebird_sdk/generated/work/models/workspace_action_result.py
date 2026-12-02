from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.work_command_result import WorkCommandResult


T = TypeVar("T", bound="WorkspaceActionResult")


@_attrs_define
class WorkspaceActionResult:
    """
    Attributes:
        image (str):
        file_ids (list[UUID]):
        result (WorkCommandResult | Unset):
    """

    image: str
    file_ids: list[UUID]
    result: WorkCommandResult | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        image = self.image

        file_ids = []
        for file_ids_item_data in self.file_ids:
            file_ids_item = str(file_ids_item_data)
            file_ids.append(file_ids_item)

        result: dict[str, Any] | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "image": image,
                "file_ids": file_ids,
            }
        )
        if result is not UNSET:
            field_dict["result"] = result

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.work_command_result import WorkCommandResult  # noqa: PLC0415

        d = dict(src_dict)
        image = d.pop("image")

        file_ids = []
        _file_ids = d.pop("file_ids")
        for file_ids_item_data in _file_ids:
            file_ids_item = UUID(file_ids_item_data)

            file_ids.append(file_ids_item)

        _result = d.pop("result", UNSET)
        result: WorkCommandResult | Unset
        if isinstance(_result, Unset):
            result = UNSET
        else:
            result = WorkCommandResult.from_dict(_result)

        workspace_action_result = cls(
            image=image,
            file_ids=file_ids,
            result=result,
        )

        return workspace_action_result
