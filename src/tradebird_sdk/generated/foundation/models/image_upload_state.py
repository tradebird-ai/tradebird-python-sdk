from enum import StrEnum


class ImageUploadState(StrEnum):
    IMAGE_UPLOAD_FAILED = "failed"
    IMAGE_UPLOAD_PREPARING = "preparing"
    IMAGE_UPLOAD_QUEUED = "queued"
    IMAGE_UPLOAD_READY = "ready"
    IMAGE_UPLOAD_UPLOADING = "uploading"

    def __str__(self) -> str:
        return str(self.value)
