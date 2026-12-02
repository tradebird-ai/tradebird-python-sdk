from enum import StrEnum


class WebhookEventResourceType(StrEnum):
    AGENTS = "agents"
    BILLING = "billing"
    BUYING_SPACE = "buying_space"
    CONNECTIONS = "connections"
    CUSTOMERS = "customers"
    DOCUMENT = "document"
    GROUPS = "groups"
    KNOWLEDGE = "knowledge"
    KNOWLEDGE_SHARING = "knowledge_sharing"
    MAILBOX = "mailbox"
    PERSONAL_CONVERSATIONS = "personal_conversations"
    RECEIVED_KNOWLEDGE = "received_knowledge"
    SANDBOX = "sandbox"
    SUPPLIER = "supplier"
    SUPPLIER_RELATIONSHIPS = "supplier_relationships"
    TRADE_SESSION = "trade_session"
    WEBHOOK_SUBSCRIPTION = "webhook_subscription"
    WORK = "work"
    WORKSPACE = "workspace"
    WORK_STATUS = "work_status"

    def __str__(self) -> str:
        return str(self.value)
