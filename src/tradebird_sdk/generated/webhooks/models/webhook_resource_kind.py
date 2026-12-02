from enum import StrEnum


class WebhookResourceKind(StrEnum):
    AGENTS = "agents"
    BILLING = "billing"
    BUYING_SPACE = "buying_space"
    BUYING_SPACE_COLLECTION = "buying_space_collection"
    CONNECTIONS = "connections"
    CUSTOMERS = "customers"
    DOCUMENT = "document"
    DOCUMENT_COLLECTION = "document_collection"
    GROUPS = "groups"
    KNOWLEDGE = "knowledge"
    KNOWLEDGE_COLLECTION = "knowledge_collection"
    KNOWLEDGE_SHARING = "knowledge_sharing"
    MAILBOX = "mailbox"
    PERSONAL_CONVERSATIONS = "personal_conversations"
    RECEIVED_KNOWLEDGE = "received_knowledge"
    SALES_ROUTING = "sales_routing"
    SANDBOX = "sandbox"
    SUPPLIER = "supplier"
    SUPPLIER_RELATIONSHIPS = "supplier_relationships"
    TRADE_SESSION = "trade_session"
    WORK = "work"
    WORKSPACE = "workspace"
    WORK_STATUS = "work_status"

    def __str__(self) -> str:
        return str(self.value)
