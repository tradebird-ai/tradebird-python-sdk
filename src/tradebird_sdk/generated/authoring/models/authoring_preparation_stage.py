from enum import StrEnum


class AuthoringPreparationStage(StrEnum):
    BUILDING_IMAGE = "building_image"
    PREPARING_ENVIRONMENT = "preparing_environment"
    RESTORING_SOURCE = "restoring_source"
    SAVING_SOURCE = "saving_source"
    STARTING_AGENT = "starting_agent"
    TRANSFERRING_IMAGE = "transferring_image"

    def __str__(self) -> str:
        return str(self.value)
