from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="DocumentAnalysisRequest")


@_attrs_define
class DocumentAnalysisRequest:
    """
    Attributes:
        question (str):
        page (int | Unset): One-based PDF page
        sheet (str | Unset): Exact spreadsheet sheet name. Omit to inspect the first sheet and list available sheets.
        row_offset (int | Unset):
        row_limit (int | Unset):  Default: 100.
        member (str | Unset): Exact member path from a ZIP or attached-email inventory. Never a filesystem path.
        region (list[float] | Unset): Optional left, top, right, bottom fractions of the selected page or image. Inspect
            a region for small text or drawing details.
    """

    question: str
    page: int | Unset = UNSET
    sheet: str | Unset = UNSET
    row_offset: int | Unset = UNSET
    row_limit: int | Unset = 100
    member: str | Unset = UNSET
    region: list[float] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        question = self.question

        page = self.page

        sheet = self.sheet

        row_offset = self.row_offset

        row_limit = self.row_limit

        member = self.member

        region: list[float] | Unset = UNSET
        if not isinstance(self.region, Unset):
            region = self.region

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "question": question,
            }
        )
        if page is not UNSET:
            field_dict["page"] = page
        if sheet is not UNSET:
            field_dict["sheet"] = sheet
        if row_offset is not UNSET:
            field_dict["row_offset"] = row_offset
        if row_limit is not UNSET:
            field_dict["row_limit"] = row_limit
        if member is not UNSET:
            field_dict["member"] = member
        if region is not UNSET:
            field_dict["region"] = region

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        question = d.pop("question")

        page = d.pop("page", UNSET)

        sheet = d.pop("sheet", UNSET)

        row_offset = d.pop("row_offset", UNSET)

        row_limit = d.pop("row_limit", UNSET)

        member = d.pop("member", UNSET)

        region = cast(list[float], d.pop("region", UNSET))

        document_analysis_request = cls(
            question=question,
            page=page,
            sheet=sheet,
            row_offset=row_offset,
            row_limit=row_limit,
            member=member,
            region=region,
        )

        return document_analysis_request
