from .operations_access_gen import AccessOperations, AsyncAccessOperations


class AssistantConversations:
    def __init__(self, operations: AccessOperations) -> None:
        self.ask = operations.ask_tradebird
        self.list = operations.list_assistant_conversations
        self.get = operations.get_assistant_conversation
        self.messages = operations.list_assistant_conversation_messages
        self.create = operations.create_assistant_conversation
        self.update = operations.update_assistant_conversation
        self.archive = operations.archive_assistant_conversation
        self.restore = operations.restore_assistant_conversation
        self.delete = operations.delete_assistant_conversation


class AsyncAssistantConversations:
    def __init__(self, operations: AsyncAccessOperations) -> None:
        self.ask = operations.ask_tradebird
        self.list = operations.list_assistant_conversations
        self.get = operations.get_assistant_conversation
        self.messages = operations.list_assistant_conversation_messages
        self.create = operations.create_assistant_conversation
        self.update = operations.update_assistant_conversation
        self.archive = operations.archive_assistant_conversation
        self.restore = operations.restore_assistant_conversation
        self.delete = operations.delete_assistant_conversation
