from enum import StrEnum


class InsightTargetKind(StrEnum):
    BUYER_AGENT_TRAINING = "buyer_agent_training"
    BUYING_SPACE = "buying_space"
    BUYING_SPACE_OUTREACH_BATCH = "buying_space_outreach_batch"
    BUYING_SPACE_SELLER = "buying_space_seller"
    MARKETPLACE_PAGE = "marketplace_page"
    SELLER_AGENT_GAP = "seller_agent_gap"
    SELLER_AGENT_OUTPUT = "seller_agent_output"
    TRADE_SESSION = "trade_session"

    def __str__(self) -> str:
        return str(self.value)
