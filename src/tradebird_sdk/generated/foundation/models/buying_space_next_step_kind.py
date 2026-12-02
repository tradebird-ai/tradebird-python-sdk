from enum import StrEnum


class BuyingSpaceNextStepKind(StrEnum):
    CAPTURE_DECISION = "capture_decision"
    CLARIFY_NEED = "clarify_need"
    COMPARE_SELLERS = "compare_sellers"
    FIND_OPTIONS = "find_options"
    INVITE_SELLERS = "invite_sellers"
    PREPARE_SELLER_REQUEST = "prepare_seller_request"
    REVIEW_RECOMMENDATION = "review_recommendation"
    REVIEW_SESSION = "review_session"

    def __str__(self) -> str:
        return str(self.value)
