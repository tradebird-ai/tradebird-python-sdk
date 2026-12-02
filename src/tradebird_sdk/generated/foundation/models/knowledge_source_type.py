from enum import StrEnum


class KnowledgeSourceType(StrEnum):
    AGENT_INFERENCE = "agent_inference"
    BUYING_SPACE = "buying_space"
    CONVERSATION = "conversation"
    CONVERSATION_MESSAGE = "conversation_message"
    DOCUMENT = "document"
    HUMAN_EDIT = "human_edit"
    KNOWLEDGE_VERSION = "knowledge_version"
    SESSION_MESSAGE = "session_message"
    TRADE_SESSION = "trade_session"

    def __str__(self) -> str:
        return str(self.value)
