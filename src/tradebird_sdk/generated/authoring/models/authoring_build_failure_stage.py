from enum import StrEnum


class AuthoringBuildFailureStage(StrEnum):
    ARTIFACT_CAPTURE = "artifact_capture"
    IMAGE_BUILD = "image_build"
    WORKER_STARTUP = "worker_startup"

    def __str__(self) -> str:
        return str(self.value)
