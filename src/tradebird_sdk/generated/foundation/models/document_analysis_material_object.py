from enum import StrEnum


class DocumentAnalysisMaterialObject(StrEnum):
    DOCUMENT_ANALYSIS_MATERIAL = "document_analysis_material"

    def __str__(self) -> str:
        return str(self.value)
