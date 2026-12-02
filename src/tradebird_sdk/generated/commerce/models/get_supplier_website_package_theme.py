from enum import StrEnum


class GetSupplierWebsitePackageTheme(StrEnum):
    DARK = "dark"
    LIGHT = "light"

    def __str__(self) -> str:
        return str(self.value)
