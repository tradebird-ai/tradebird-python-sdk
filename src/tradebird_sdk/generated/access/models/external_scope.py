from enum import StrEnum


class ExternalScope(StrEnum):
    ACCOUNTREAD = "account:read"
    ACCOUNTWRITE = "account:write"
    AGENTSREAD = "agents:read"
    AGENTSWRITE = "agents:write"
    CONVERSATIONSREAD = "conversations:read"
    CONVERSATIONSWRITE = "conversations:write"
    GROUPSREAD = "groups:read"
    GROUPSWRITE = "groups:write"
    INTEGRATIONSREAD = "integrations:read"
    INTEGRATIONSWRITE = "integrations:write"
    KNOWLEDGEREAD = "knowledge:read"
    KNOWLEDGEWRITE = "knowledge:write"
    MODELSREAD = "models:read"
    MODELSWRITE = "models:write"
    SANDBOXREAD = "sandbox:read"
    SANDBOXWRITE = "sandbox:write"
    SUPPLIERREAD = "supplier:read"
    SUPPLIERWRITE = "supplier:write"
    USAGEREAD = "usage:read"
    USAGEWRITE = "usage:write"
    WORKSPACEREAD = "workspace:read"
    WORKSPACEWRITE = "workspace:write"

    def __str__(self) -> str:
        return str(self.value)
