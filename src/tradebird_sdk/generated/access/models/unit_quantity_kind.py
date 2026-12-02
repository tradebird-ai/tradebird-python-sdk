from enum import StrEnum


class UnitQuantityKind(StrEnum):
    UNIT_QUANTITY_KIND_AREA = "area"
    UNIT_QUANTITY_KIND_COUNT = "count"
    UNIT_QUANTITY_KIND_LENGTH = "length"
    UNIT_QUANTITY_KIND_MASS = "mass"
    UNIT_QUANTITY_KIND_PACKAGE = "package"
    UNIT_QUANTITY_KIND_SERVICE = "service"
    UNIT_QUANTITY_KIND_TIME = "time"
    UNIT_QUANTITY_KIND_VOLUME = "volume"

    def __str__(self) -> str:
        return str(self.value)
