from enum import StrEnum


class CodingReferenceSection(StrEnum):
    CONNECTIONS = "connections"
    INSTRUCTIONS = "instructions"
    KNOWLEDGE = "knowledge"
    MODEL = "model"
    NAME = "name"
    OPERATIONS = "operations"
    POLICY = "policy"
    SKILLS = "skills"

    def __str__(self) -> str:
        return str(self.value)
