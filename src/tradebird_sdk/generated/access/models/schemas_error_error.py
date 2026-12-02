from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="SchemasErrorError")


@_attrs_define
class SchemasErrorError:
    """
    Attributes:
        type_ (str):
        code (str):
        message (str):
        request_id (str | Unset):
        current_version_id (UUID | Unset):
        param (str | Unset):
    """

    type_: str
    code: str
    message: str
    request_id: str | Unset = UNSET
    current_version_id: UUID | Unset = UNSET
    param: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        code = self.code

        message = self.message

        request_id = self.request_id

        current_version_id: str | Unset = UNSET
        if not isinstance(self.current_version_id, Unset):
            current_version_id = str(self.current_version_id)

        param = self.param

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "code": code,
                "message": message,
            }
        )
        if request_id is not UNSET:
            field_dict["request_id"] = request_id
        if current_version_id is not UNSET:
            field_dict["current_version_id"] = current_version_id
        if param is not UNSET:
            field_dict["param"] = param

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = d.pop("type")

        code = d.pop("code")

        message = d.pop("message")

        request_id = d.pop("request_id", UNSET)

        _current_version_id = d.pop("current_version_id", UNSET)
        current_version_id: UUID | Unset
        if isinstance(_current_version_id, Unset):
            current_version_id = UNSET
        else:
            current_version_id = UUID(_current_version_id)

        param = d.pop("param", UNSET)

        schemas_error_error = cls(
            type_=type_,
            code=code,
            message=message,
            request_id=request_id,
            current_version_id=current_version_id,
            param=param,
        )

        return schemas_error_error
