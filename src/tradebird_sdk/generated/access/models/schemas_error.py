from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.schemas_error_error import SchemasErrorError


T = TypeVar("T", bound="SchemasError")


@_attrs_define
class SchemasError:
    """
    Attributes:
        error (SchemasErrorError):
    """

    error: SchemasErrorError

    def to_dict(self) -> dict[str, Any]:
        error = self.error.to_dict()

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "error": error,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.schemas_error_error import SchemasErrorError  # noqa: PLC0415

        d = dict(src_dict)
        error = SchemasErrorError.from_dict(d.pop("error"))

        schemas_error = cls(
            error=error,
        )

        return schemas_error
