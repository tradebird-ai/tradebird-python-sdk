from enum import StrEnum


class WebhookLifecycleDataChange(StrEnum):
    ACCESS_CHANGED = "access_changed"
    APPLY_REQUESTED = "apply_requested"
    APPROVED = "approved"
    ARCHIVED = "archived"
    CANCELLED = "cancelled"
    CHANGED = "changed"
    COMPLETED = "completed"
    CREATED = "created"
    DELETED = "deleted"
    EXPIRED = "expired"
    FAILED = "failed"
    INTERRUPTED = "interrupted"
    PREVIEWED = "previewed"
    PUBLISHED = "published"
    REJECTED = "rejected"
    RESTORED = "restored"
    REVOKED = "revoked"
    STARTED = "started"
    STOPPED = "stopped"
    UNPUBLISHED = "unpublished"
    UPDATED = "updated"
    WAITING = "waiting"

    def __str__(self) -> str:
        return str(self.value)
