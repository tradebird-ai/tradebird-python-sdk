from enum import StrEnum


class PreviewSupplierProductImportBodyMode(StrEnum):
    UPSERT = "upsert"

    def __str__(self) -> str:
        return str(self.value)
