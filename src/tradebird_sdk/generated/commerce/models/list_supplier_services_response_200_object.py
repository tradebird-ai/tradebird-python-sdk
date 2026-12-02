from enum import StrEnum


class ListSupplierServicesResponse200Object(StrEnum):
    LIST = "list"

    def __str__(self) -> str:
        return str(self.value)
