from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

if TYPE_CHECKING:
    from ..models.code_entry import CodeEntry


T = TypeVar("T", bound="RegisterPrivateCode")


@_attrs_define
class RegisterPrivateCode:
    """
    Attributes:
        digest (str):
        entries (list[CodeEntry]):
    """

    digest: str
    entries: list[CodeEntry]

    def to_dict(self) -> dict[str, Any]:
        digest = self.digest

        entries = []
        for entries_item_data in self.entries:
            entries_item = entries_item_data.to_dict()
            entries.append(entries_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "digest": digest,
                "entries": entries,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.code_entry import CodeEntry  # noqa: PLC0415

        d = dict(src_dict)
        digest = d.pop("digest")

        entries = []
        _entries = d.pop("entries")
        for entries_item_data in _entries:
            entries_item = CodeEntry.from_dict(entries_item_data)

            entries.append(entries_item)

        register_private_code = cls(
            digest=digest,
            entries=entries,
        )

        return register_private_code
