"""Contains all the data models used in inputs/outputs"""

from .access_directory import AccessDirectory
from .access_group import AccessGroup
from .access_group_list import AccessGroupList
from .access_person import AccessPerson
from .access_resource_reference import AccessResourceReference
from .access_resource_reference_kind import AccessResourceReferenceKind
from .access_subject import AccessSubject
from .add_buying_space_seller_request import AddBuyingSpaceSellerRequest
from .agent_activation_binding import AgentActivationBinding
from .agent_approval_target import AgentApprovalTarget
from .agent_approval_target_kind import AgentApprovalTargetKind
from .agent_candidate import AgentCandidate
from .agent_code_artifact import AgentCodeArtifact
from .agent_code_artifact_execution import AgentCodeArtifactExecution
from .agent_code_reference import AgentCodeReference
from .agent_code_reference_kind import AgentCodeReferenceKind
from .agent_connection_requirement import AgentConnectionRequirement
from .agent_connection_requirement_owner import AgentConnectionRequirementOwner
from .agent_definition import AgentDefinition
from .agent_definition_schema_version import AgentDefinitionSchemaVersion
from .agent_draft import AgentDraft
from .agent_export import AgentExport
from .agent_identity import AgentIdentity
from .agent_identity_list import AgentIdentityList
from .agent_knowledge_binding import AgentKnowledgeBinding
from .agent_knowledge_binding_audience import AgentKnowledgeBindingAudience
from .agent_knowledge_binding_mode import AgentKnowledgeBindingMode
from .agent_knowledge_read import AgentKnowledgeRead
from .agent_knowledge_result import AgentKnowledgeResult
from .agent_knowledge_result_freshness import AgentKnowledgeResultFreshness
from .agent_model import AgentModel
from .agent_model_funding import AgentModelFunding
from .agent_network_definition import AgentNetworkDefinition
from .agent_network_definition_knowledge_access import AgentNetworkDefinitionKnowledgeAccess
from .agent_operation_setting import AgentOperationSetting
from .agent_operation_setting_approval import AgentOperationSettingApproval
from .agent_operation_setting_effect import AgentOperationSettingEffect
from .agent_policy import AgentPolicy
from .agent_policy_invocation import AgentPolicyInvocation
from .agent_revision import AgentRevision
from .agent_revision_kind import AgentRevisionKind
from .agent_revision_list import AgentRevisionList
from .agent_sharing_grant import AgentSharingGrant
from .agent_sharing_grant_list import AgentSharingGrantList
from .agent_sharing_item import AgentSharingItem
from .agent_sharing_item_kind import AgentSharingItemKind
from .agent_sharing_items import AgentSharingItems
from .agent_skill import AgentSkill
from .agent_validation import AgentValidation
from .agent_validation_issue import AgentValidationIssue
from .agent_validation_issue_code import AgentValidationIssueCode
from .approval_action import ApprovalAction
from .approval_action_family import ApprovalActionFamily
from .approval_request import ApprovalRequest
from .approval_request_object import ApprovalRequestObject
from .approval_request_preview_payload import ApprovalRequestPreviewPayload
from .approval_requested_by_kind import ApprovalRequestedByKind
from .approval_share_knowledge_recipient_request import ApprovalShareKnowledgeRecipientRequest
from .approval_status import ApprovalStatus
from .approve_agent_sharing import ApproveAgentSharing
from .approve_buying_space_seller_agent_outreach_request import (
    ApproveBuyingSpaceSellerAgentOutreachRequest,
)
from .approve_buying_space_seller_agent_outreach_seller import (
    ApproveBuyingSpaceSellerAgentOutreachSeller,
)
from .bulk_upload_job_info import BulkUploadJobInfo
from .buying_outreach_list import BuyingOutreachList
from .buying_overview import BuyingOverview
from .buying_overview_list import BuyingOverviewList
from .buying_overview_source import BuyingOverviewSource
from .buying_overview_source_setting import BuyingOverviewSourceSetting
from .buying_overview_status import BuyingOverviewStatus
from .buying_space import BuyingSpace
from .buying_space_brief import BuyingSpaceBrief
from .buying_space_context import BuyingSpaceContext
from .buying_space_context_section import BuyingSpaceContextSection
from .buying_space_context_section_status import BuyingSpaceContextSectionStatus
from .buying_space_decision_context import BuyingSpaceDecisionContext
from .buying_space_decision_context_status import BuyingSpaceDecisionContextStatus
from .buying_space_next_step import BuyingSpaceNextStep
from .buying_space_next_step_kind import BuyingSpaceNextStepKind
from .buying_space_object import BuyingSpaceObject
from .buying_space_outreach_batch import BuyingSpaceOutreachBatch
from .buying_space_outreach_batch_object import BuyingSpaceOutreachBatchObject
from .buying_space_outreach_dispatch_status import BuyingSpaceOutreachDispatchStatus
from .buying_space_outreach_purpose import BuyingSpaceOutreachPurpose
from .buying_space_outreach_route_kind import BuyingSpaceOutreachRouteKind
from .buying_space_outreach_seller import BuyingSpaceOutreachSeller
from .buying_space_outreach_seller_object import BuyingSpaceOutreachSellerObject
from .buying_space_outreach_status import BuyingSpaceOutreachStatus
from .buying_space_seller import BuyingSpaceSeller
from .buying_space_seller_comparison import BuyingSpaceSellerComparison
from .buying_space_seller_comparison_object import BuyingSpaceSellerComparisonObject
from .buying_space_seller_lane_status import BuyingSpaceSellerLaneStatus
from .buying_space_seller_object import BuyingSpaceSellerObject
from .buying_space_seller_readiness import BuyingSpaceSellerReadiness
from .buying_space_seller_source_kind import BuyingSpaceSellerSourceKind
from .buying_space_seller_state import BuyingSpaceSellerState
from .buying_space_status import BuyingSpaceStatus
from .buying_space_title_source import BuyingSpaceTitleSource
from .buying_space_with_sessions import BuyingSpaceWithSessions
from .buying_space_workspace import BuyingSpaceWorkspace
from .buying_space_workspace_object import BuyingSpaceWorkspaceObject
from .change_source_maintenance import ChangeSourceMaintenance
from .change_source_maintenance_action import ChangeSourceMaintenanceAction
from .code_entry import CodeEntry
from .code_operation import CodeOperation
from .code_operation_effect import CodeOperationEffect
from .code_operation_input_schema import CodeOperationInputSchema
from .code_operation_output_schema import CodeOperationOutputSchema
from .company_key_resource_access import CompanyKeyResourceAccess
from .company_key_resource_access_access_level import CompanyKeyResourceAccessAccessLevel
from .compare_knowledge_content import CompareKnowledgeContent
from .complete_image_upload import CompleteImageUpload
from .configure_direct_connection import ConfigureDirectConnection
from .configured_connection_action import ConfiguredConnectionAction
from .confirm_integration_setup import ConfirmIntegrationSetup
from .connection import Connection
from .connection_access import ConnectionAccess
from .connection_action_configuration import ConnectionActionConfiguration
from .connection_action_configuration_properties import ConnectionActionConfigurationProperties
from .connection_action_definition import ConnectionActionDefinition
from .connection_action_definition_effect import ConnectionActionDefinitionEffect
from .connection_action_definition_schema_type_0 import ConnectionActionDefinitionSchemaType0
from .connection_action_definition_support import ConnectionActionDefinitionSupport
from .connection_action_list import ConnectionActionList
from .connection_action_options import ConnectionActionOptions
from .connection_action_options_context_type_0 import ConnectionActionOptionsContextType0
from .connection_action_options_request import ConnectionActionOptionsRequest
from .connection_action_options_request_previous import ConnectionActionOptionsRequestPrevious
from .connection_action_property import ConnectionActionProperty
from .connection_attachment_request import ConnectionAttachmentRequest
from .connection_binding import ConnectionBinding
from .connection_grant import ConnectionGrant
from .connection_grant_list import ConnectionGrantList
from .connection_list import ConnectionList
from .connection_owner import ConnectionOwner
from .conversation_scope_kind import ConversationScopeKind
from .create_agent_identity import CreateAgentIdentity
from .create_buying_space_request import CreateBuyingSpaceRequest
from .create_document_request import CreateDocumentRequest
from .create_document_request_extensions import CreateDocumentRequestExtensions
from .create_image_upload import CreateImageUpload
from .create_knowledge_request import CreateKnowledgeRequest
from .create_knowledge_request_structured_data import CreateKnowledgeRequestStructuredData
from .create_share_knowledge_approval_request import CreateShareKnowledgeApprovalRequest
from .create_shared_folder import CreateSharedFolder
from .credential_location import CredentialLocation
from .customer_conversation import CustomerConversation
from .customer_conversation_list import CustomerConversationList
from .customer_record import CustomerRecord
from .customer_record_kind import CustomerRecordKind
from .customer_record_list import CustomerRecordList
from .decide_teaching_proposal import DecideTeachingProposal
from .decide_teaching_proposal_decision import DecideTeachingProposalDecision
from .delegation_reference import DelegationReference
from .direct_connection_configuration import DirectConnectionConfiguration
from .direct_connection_configuration_configuration import (
    DirectConnectionConfigurationConfiguration,
)
from .direct_connection_details import DirectConnectionDetails
from .direct_connection_details_configuration import DirectConnectionDetailsConfiguration
from .direct_runtime_binding import DirectRuntimeBinding
from .direct_runtime_binding_configuration import DirectRuntimeBindingConfiguration
from .direct_runtime_binding_secrets import DirectRuntimeBindingSecrets
from .document import Document
from .document_analysis_material import DocumentAnalysisMaterial
from .document_analysis_material_object import DocumentAnalysisMaterialObject
from .document_analysis_request import DocumentAnalysisRequest
from .document_bulk_upload_file import DocumentBulkUploadFile
from .document_bulk_upload_manifest import DocumentBulkUploadManifest
from .document_bulk_upload_response import DocumentBulkUploadResponse
from .document_bulk_upload_status import DocumentBulkUploadStatus
from .document_bulk_upload_status_phase import DocumentBulkUploadStatusPhase
from .document_catalogue import DocumentCatalogue
from .document_content_query import DocumentContentQuery
from .document_deletion import DocumentDeletion
from .document_excerpt import DocumentExcerpt
from .document_extensions import DocumentExtensions
from .document_ingestion_status import DocumentIngestionStatus
from .document_query import DocumentQuery
from .document_type import DocumentType
from .document_upload_manifest import DocumentUploadManifest
from .document_upload_options import DocumentUploadOptions
from .document_upload_options_knowledge_root_kind import DocumentUploadOptionsKnowledgeRootKind
from .document_upload_response import DocumentUploadResponse
from .document_upload_status import DocumentUploadStatus
from .document_upload_status_phase import DocumentUploadStatusPhase
from .draft_buying_space_seller_agent_outreach_request import (
    DraftBuyingSpaceSellerAgentOutreachRequest,
)
from .draft_buying_space_seller_agent_outreach_request_messages_item import (
    DraftBuyingSpaceSellerAgentOutreachRequestMessagesItem,
)
from .edit_knowledge_content import EditKnowledgeContent
from .error import Error
from .error_error import ErrorError
from .execution_reference import ExecutionReference
from .image_upload import ImageUpload
from .image_upload_agent import ImageUploadAgent
from .image_upload_credentials import ImageUploadCredentials
from .image_upload_state import ImageUploadState
from .ingestion_job import IngestionJob
from .ingestion_source_type import IngestionSourceType
from .integration_app import IntegrationApp
from .integration_app_auth_type import IntegrationAppAuthType
from .integration_app_list import IntegrationAppList
from .integration_app_request import IntegrationAppRequest
from .integration_credential_field import IntegrationCredentialField
from .integration_credential_input import IntegrationCredentialInput
from .integration_credential_input_values import IntegrationCredentialInputValues
from .integration_credential_method import IntegrationCredentialMethod
from .integration_credential_option import IntegrationCredentialOption
from .integration_setup_account import IntegrationSetupAccount
from .integration_setup_account_list import IntegrationSetupAccountList
from .invitation_email_delivery_status import InvitationEmailDeliveryStatus
from .invitation_status import InvitationStatus
from .knowledge import Knowledge
from .knowledge_binding_type_0 import KnowledgeBindingType0
from .knowledge_binding_type_0_kind import KnowledgeBindingType0Kind
from .knowledge_binding_type_1 import KnowledgeBindingType1
from .knowledge_binding_type_1_kind import KnowledgeBindingType1Kind
from .knowledge_catalogue import KnowledgeCatalogue
from .knowledge_change import KnowledgeChange
from .knowledge_content import KnowledgeContent
from .knowledge_content_kind import KnowledgeContentKind
from .knowledge_created_by_kind import KnowledgeCreatedByKind
from .knowledge_excerpt import KnowledgeExcerpt
from .knowledge_file_ref import KnowledgeFileRef
from .knowledge_file_role import KnowledgeFileRole
from .knowledge_history import KnowledgeHistory
from .knowledge_link_target_type import KnowledgeLinkTargetType
from .knowledge_node_kind import KnowledgeNodeKind
from .knowledge_object import KnowledgeObject
from .knowledge_processing import KnowledgeProcessing
from .knowledge_processing_status import KnowledgeProcessingStatus
from .knowledge_query import KnowledgeQuery
from .knowledge_record_kind import KnowledgeRecordKind
from .knowledge_relationship import KnowledgeRelationship
from .knowledge_replacement import KnowledgeReplacement
from .knowledge_root_kind import KnowledgeRootKind
from .knowledge_scope import KnowledgeScope
from .knowledge_share import KnowledgeShare
from .knowledge_share_object import KnowledgeShareObject
from .knowledge_sharing_decision import KnowledgeSharingDecision
from .knowledge_sharing_decision_decision import KnowledgeSharingDecisionDecision
from .knowledge_source_claim_kind import KnowledgeSourceClaimKind
from .knowledge_source_ref import KnowledgeSourceRef
from .knowledge_source_ref_metadata import KnowledgeSourceRefMetadata
from .knowledge_source_type import KnowledgeSourceType
from .knowledge_version import KnowledgeVersion
from .knowledge_version_file import KnowledgeVersionFile
from .knowledge_version_file_object import KnowledgeVersionFileObject
from .knowledge_version_object import KnowledgeVersionObject
from .knowledge_version_structured_data import KnowledgeVersionStructuredData
from .knowledge_version_summary import KnowledgeVersionSummary
from .knowledge_visibility import KnowledgeVisibility
from .link_customer_conversation_body import LinkCustomerConversationBody
from .list_customer_records_kind import ListCustomerRecordsKind
from .mailbox_activation import MailboxActivation
from .mailbox_activation_change import MailboxActivationChange
from .mailbox_activation_change_action import MailboxActivationChangeAction
from .mailbox_activation_input import MailboxActivationInput
from .mailbox_activation_list import MailboxActivationList
from .mailbox_activation_state import MailboxActivationState
from .mailbox_attachment import MailboxAttachment
from .mailbox_inquiry import MailboxInquiry
from .mailbox_inquiry_change import MailboxInquiryChange
from .mailbox_inquiry_change_action import MailboxInquiryChangeAction
from .mailbox_inquiry_detail import MailboxInquiryDetail
from .mailbox_inquiry_list import MailboxInquiryList
from .mailbox_inquiry_state import MailboxInquiryState
from .mailbox_message import MailboxMessage
from .mailbox_notification_destination import MailboxNotificationDestination
from .mailbox_target import MailboxTarget
from .mailbox_target_provider import MailboxTargetProvider
from .marketplace_business_email_candidate import MarketplaceBusinessEmailCandidate
from .marketplace_business_email_candidate_object import MarketplaceBusinessEmailCandidateObject
from .marketplace_business_email_candidate_recipient_kind import (
    MarketplaceBusinessEmailCandidateRecipientKind,
)
from .marketplace_product_offering_attachment import MarketplaceProductOfferingAttachment
from .marketplace_product_offering_attachment_kind import MarketplaceProductOfferingAttachmentKind
from .marketplace_product_offering_input import MarketplaceProductOfferingInput
from .marketplace_product_offering_input_kind import MarketplaceProductOfferingInputKind
from .marketplace_service_offering_attachment import MarketplaceServiceOfferingAttachment
from .marketplace_service_offering_attachment_kind import MarketplaceServiceOfferingAttachmentKind
from .marketplace_service_offering_input import MarketplaceServiceOfferingInput
from .marketplace_service_offering_input_kind import MarketplaceServiceOfferingInputKind
from .network_access import NetworkAccess
from .network_access_requirement import NetworkAccessRequirement
from .network_live_handler import NetworkLiveHandler
from .network_live_handler_output_schema import NetworkLiveHandlerOutputSchema
from .network_media import NetworkMedia
from .network_media_content_type import NetworkMediaContentType
from .network_page import NetworkPage
from .network_page_kind import NetworkPageKind
from .network_sharing_rule import NetworkSharingRule
from .network_tool import NetworkTool
from .operation_reference import OperationReference
from .pending_request_type_0 import PendingRequestType0
from .pending_request_type_0_kind import PendingRequestType0Kind
from .pending_request_type_1 import PendingRequestType1
from .pending_request_type_1_kind import PendingRequestType1Kind
from .pending_request_type_2 import PendingRequestType2
from .pending_request_type_2_kind import PendingRequestType2Kind
from .personal_preferences import PersonalPreferences
from .personal_preferences_primary_goal import PersonalPreferencesPrimaryGoal
from .plan_item import PlanItem
from .plan_item_kind import PlanItemKind
from .plan_item_metadata import PlanItemMetadata
from .plan_item_status import PlanItemStatus
from .product_search_cache_metadata import ProductSearchCacheMetadata
from .product_search_cache_mode import ProductSearchCacheMode
from .product_search_cache_status import ProductSearchCacheStatus
from .product_search_condition import ProductSearchCondition
from .product_search_item import ProductSearchItem
from .product_search_link_kind import ProductSearchLinkKind
from .product_search_money import ProductSearchMoney
from .product_search_offer import ProductSearchOffer
from .product_search_offers_request import ProductSearchOffersRequest
from .product_search_offers_response import ProductSearchOffersResponse
from .product_search_offers_response_object import ProductSearchOffersResponseObject
from .product_search_offers_response_provider import ProductSearchOffersResponseProvider
from .product_search_request import ProductSearchRequest
from .product_search_response import ProductSearchResponse
from .product_search_response_object import ProductSearchResponseObject
from .product_search_response_provider import ProductSearchResponseProvider
from .product_search_sort import ProductSearchSort
from .provider_permissions import ProviderPermissions
from .provider_permissions_status import ProviderPermissionsStatus
from .received_knowledge_content import ReceivedKnowledgeContent
from .received_knowledge_content_object import ReceivedKnowledgeContentObject
from .received_knowledge_share import ReceivedKnowledgeShare
from .received_knowledge_share_object import ReceivedKnowledgeShareObject
from .received_knowledge_share_page import ReceivedKnowledgeSharePage
from .received_knowledge_share_page_object import ReceivedKnowledgeSharePageObject
from .received_knowledge_share_query import ReceivedKnowledgeShareQuery
from .record_marketplace_business_email_candidate_request import (
    RecordMarketplaceBusinessEmailCandidateRequest,
)
from .record_marketplace_business_email_candidate_request_recipient_kind import (
    RecordMarketplaceBusinessEmailCandidateRequestRecipientKind,
)
from .recover_resource_access import RecoverResourceAccess
from .recovery_candidate import RecoveryCandidate
from .recovery_candidate_list import RecoveryCandidateList
from .recovery_resource_kind import RecoveryResourceKind
from .regional_context import RegionalContext
from .register_private_code import RegisterPrivateCode
from .replace_integration_credentials import ReplaceIntegrationCredentials
from .replace_integration_credentials_values import ReplaceIntegrationCredentialsValues
from .replace_knowledge_content import ReplaceKnowledgeContent
from .report_teaching_observation import ReportTeachingObservation
from .resource_access import ResourceAccess
from .resource_access_context_kind import ResourceAccessContextKind
from .resource_access_level import ResourceAccessLevel
from .resource_grant import ResourceGrant
from .restore_agent_revision import RestoreAgentRevision
from .restore_knowledge_content import RestoreKnowledgeContent
from .runner_credential import RunnerCredential
from .runner_enrollment import RunnerEnrollment
from .runner_session import RunnerSession
from .runner_session_protocol_version import RunnerSessionProtocolVersion
from .save_access_group import SaveAccessGroup
from .save_agent_draft import SaveAgentDraft
from .save_customer_record import SaveCustomerRecord
from .save_customer_record_kind import SaveCustomerRecordKind
from .save_source_maintenance import SaveSourceMaintenance
from .save_source_maintenance_mode import SaveSourceMaintenanceMode
from .search_catalogue import SearchCatalogue
from .search_request import SearchRequest
from .search_request_result_types_item import SearchRequestResultTypesItem
from .search_result import SearchResult
from .search_result_result_type import SearchResultResultType
from .send_teaching_message import SendTeachingMessage
from .session_agent_participant import SessionAgentParticipant
from .session_context_catalogue import SessionContextCatalogue
from .session_context_query import SessionContextQuery
from .session_human_participant import SessionHumanParticipant
from .session_layer import SessionLayer
from .session_message import SessionMessage
from .session_message_actor_kind import SessionMessageActorKind
from .session_message_attachment import SessionMessageAttachment
from .session_message_attachment_object import SessionMessageAttachmentObject
from .session_message_catalogue import SessionMessageCatalogue
from .session_message_external_email_delivery_status import (
    SessionMessageExternalEmailDeliveryStatus,
)
from .session_message_metadata import SessionMessageMetadata
from .session_message_object import SessionMessageObject
from .session_message_query import SessionMessageQuery
from .session_message_query_layer import SessionMessageQueryLayer
from .session_message_type import SessionMessageType
from .session_participant_role import SessionParticipantRole
from .session_participants import SessionParticipants
from .session_private_chat_summary import SessionPrivateChatSummary
from .session_private_chat_summary_object import SessionPrivateChatSummaryObject
from .set_resource_access import SetResourceAccess
from .setup import Setup
from .setup_authorization import SetupAuthorization
from .setup_callback import SetupCallback
from .setup_preferences import SetupPreferences
from .setup_reconnect_method import SetupReconnectMethod
from .setup_request import SetupRequest
from .setup_status import SetupStatus
from .shared_knowledge_version import SharedKnowledgeVersion
from .shared_knowledge_version_object import SharedKnowledgeVersionObject
from .skipped_file_info import SkippedFileInfo
from .source_item import SourceItem
from .source_maintenance import SourceMaintenance
from .source_maintenance_mode import SourceMaintenanceMode
from .source_maintenance_state import SourceMaintenanceState
from .source_selection import SourceSelection
from .source_selection_kind import SourceSelectionKind
from .source_selection_preview import SourceSelectionPreview
from .source_selection_request import SourceSelectionRequest
from .start_teaching_conversation import StartTeachingConversation
from .start_teaching_conversation_mode import StartTeachingConversationMode
from .teaching_change import TeachingChange
from .teaching_change_kind import TeachingChangeKind
from .teaching_conversation import TeachingConversation
from .teaching_conversation_list import TeachingConversationList
from .teaching_conversation_mode import TeachingConversationMode
from .teaching_message import TeachingMessage
from .teaching_message_role import TeachingMessageRole
from .teaching_observation import TeachingObservation
from .teaching_observation_list import TeachingObservationList
from .teaching_proposal import TeachingProposal
from .teaching_proposal_status import TeachingProposalStatus
from .teaching_question import TeachingQuestion
from .teaching_question_choices_item import TeachingQuestionChoicesItem
from .teaching_turn import TeachingTurn
from .trade_bird_palette import TradeBirdPalette
from .trade_session import TradeSession
from .trade_session_detailed import TradeSessionDetailed
from .trade_session_detailed_buying_space import TradeSessionDetailedBuyingSpace
from .trade_session_detailed_counterparty import TradeSessionDetailedCounterparty
from .trade_session_detailed_my_role import TradeSessionDetailedMyRole
from .trade_session_object import TradeSessionObject
from .trade_session_summary import TradeSessionSummary
from .trade_session_summary_actor_kind import TradeSessionSummaryActorKind
from .trade_session_summary_buying_space import TradeSessionSummaryBuyingSpace
from .trade_session_summary_counterparty import TradeSessionSummaryCounterparty
from .trade_session_summary_latest_message_type_0 import TradeSessionSummaryLatestMessageType0
from .trade_session_summary_marketplace_company_type_0 import (
    TradeSessionSummaryMarketplaceCompanyType0,
)
from .trade_session_summary_object import TradeSessionSummaryObject
from .trade_session_workspace import TradeSessionWorkspace
from .trade_session_workspace_object import TradeSessionWorkspaceObject
from .unpublish_agent import UnpublishAgent
from .update_buying_space_request import UpdateBuyingSpaceRequest
from .update_buying_space_status_request import UpdateBuyingSpaceStatusRequest
from .update_document_request import UpdateDocumentRequest
from .update_document_request_extensions import UpdateDocumentRequestExtensions
from .update_knowledge_request import UpdateKnowledgeRequest
from .upload_workspace_document_body import UploadWorkspaceDocumentBody
from .upload_workspace_documents_bulk_body import UploadWorkspaceDocumentsBulkBody
from .work_reference import WorkReference
from .work_scratchpad import WorkScratchpad
from .work_scratchpad_update import WorkScratchpadUpdate
from .work_scratchpad_values import WorkScratchpadValues

__all__ = (
    "AccessDirectory",
    "AccessGroup",
    "AccessGroupList",
    "AccessPerson",
    "AccessResourceReference",
    "AccessResourceReferenceKind",
    "AccessSubject",
    "AddBuyingSpaceSellerRequest",
    "AgentActivationBinding",
    "AgentApprovalTarget",
    "AgentApprovalTargetKind",
    "AgentCandidate",
    "AgentCodeArtifact",
    "AgentCodeArtifactExecution",
    "AgentCodeReference",
    "AgentCodeReferenceKind",
    "AgentConnectionRequirement",
    "AgentConnectionRequirementOwner",
    "AgentDefinition",
    "AgentDefinitionSchemaVersion",
    "AgentDraft",
    "AgentExport",
    "AgentIdentity",
    "AgentIdentityList",
    "AgentKnowledgeBinding",
    "AgentKnowledgeBindingAudience",
    "AgentKnowledgeBindingMode",
    "AgentKnowledgeRead",
    "AgentKnowledgeResult",
    "AgentKnowledgeResultFreshness",
    "AgentModel",
    "AgentModelFunding",
    "AgentNetworkDefinition",
    "AgentNetworkDefinitionKnowledgeAccess",
    "AgentOperationSetting",
    "AgentOperationSettingApproval",
    "AgentOperationSettingEffect",
    "AgentPolicy",
    "AgentPolicyInvocation",
    "AgentRevision",
    "AgentRevisionKind",
    "AgentRevisionList",
    "AgentSharingGrant",
    "AgentSharingGrantList",
    "AgentSharingItem",
    "AgentSharingItemKind",
    "AgentSharingItems",
    "AgentSkill",
    "AgentValidation",
    "AgentValidationIssue",
    "AgentValidationIssueCode",
    "ApprovalAction",
    "ApprovalActionFamily",
    "ApprovalRequest",
    "ApprovalRequestedByKind",
    "ApprovalRequestObject",
    "ApprovalRequestPreviewPayload",
    "ApprovalShareKnowledgeRecipientRequest",
    "ApprovalStatus",
    "ApproveAgentSharing",
    "ApproveBuyingSpaceSellerAgentOutreachRequest",
    "ApproveBuyingSpaceSellerAgentOutreachSeller",
    "BulkUploadJobInfo",
    "BuyingOutreachList",
    "BuyingOverview",
    "BuyingOverviewList",
    "BuyingOverviewSource",
    "BuyingOverviewSourceSetting",
    "BuyingOverviewStatus",
    "BuyingSpace",
    "BuyingSpaceBrief",
    "BuyingSpaceContext",
    "BuyingSpaceContextSection",
    "BuyingSpaceContextSectionStatus",
    "BuyingSpaceDecisionContext",
    "BuyingSpaceDecisionContextStatus",
    "BuyingSpaceNextStep",
    "BuyingSpaceNextStepKind",
    "BuyingSpaceObject",
    "BuyingSpaceOutreachBatch",
    "BuyingSpaceOutreachBatchObject",
    "BuyingSpaceOutreachDispatchStatus",
    "BuyingSpaceOutreachPurpose",
    "BuyingSpaceOutreachRouteKind",
    "BuyingSpaceOutreachSeller",
    "BuyingSpaceOutreachSellerObject",
    "BuyingSpaceOutreachStatus",
    "BuyingSpaceSeller",
    "BuyingSpaceSellerComparison",
    "BuyingSpaceSellerComparisonObject",
    "BuyingSpaceSellerLaneStatus",
    "BuyingSpaceSellerObject",
    "BuyingSpaceSellerReadiness",
    "BuyingSpaceSellerSourceKind",
    "BuyingSpaceSellerState",
    "BuyingSpaceStatus",
    "BuyingSpaceTitleSource",
    "BuyingSpaceWithSessions",
    "BuyingSpaceWorkspace",
    "BuyingSpaceWorkspaceObject",
    "ChangeSourceMaintenance",
    "ChangeSourceMaintenanceAction",
    "CodeEntry",
    "CodeOperation",
    "CodeOperationEffect",
    "CodeOperationInputSchema",
    "CodeOperationOutputSchema",
    "CompanyKeyResourceAccess",
    "CompanyKeyResourceAccessAccessLevel",
    "CompareKnowledgeContent",
    "CompleteImageUpload",
    "ConfiguredConnectionAction",
    "ConfigureDirectConnection",
    "ConfirmIntegrationSetup",
    "Connection",
    "ConnectionAccess",
    "ConnectionActionConfiguration",
    "ConnectionActionConfigurationProperties",
    "ConnectionActionDefinition",
    "ConnectionActionDefinitionEffect",
    "ConnectionActionDefinitionSchemaType0",
    "ConnectionActionDefinitionSupport",
    "ConnectionActionList",
    "ConnectionActionOptions",
    "ConnectionActionOptionsContextType0",
    "ConnectionActionOptionsRequest",
    "ConnectionActionOptionsRequestPrevious",
    "ConnectionActionProperty",
    "ConnectionAttachmentRequest",
    "ConnectionBinding",
    "ConnectionGrant",
    "ConnectionGrantList",
    "ConnectionList",
    "ConnectionOwner",
    "ConversationScopeKind",
    "CreateAgentIdentity",
    "CreateBuyingSpaceRequest",
    "CreateDocumentRequest",
    "CreateDocumentRequestExtensions",
    "CreateImageUpload",
    "CreateKnowledgeRequest",
    "CreateKnowledgeRequestStructuredData",
    "CreateSharedFolder",
    "CreateShareKnowledgeApprovalRequest",
    "CredentialLocation",
    "CustomerConversation",
    "CustomerConversationList",
    "CustomerRecord",
    "CustomerRecordKind",
    "CustomerRecordList",
    "DecideTeachingProposal",
    "DecideTeachingProposalDecision",
    "DelegationReference",
    "DirectConnectionConfiguration",
    "DirectConnectionConfigurationConfiguration",
    "DirectConnectionDetails",
    "DirectConnectionDetailsConfiguration",
    "DirectRuntimeBinding",
    "DirectRuntimeBindingConfiguration",
    "DirectRuntimeBindingSecrets",
    "Document",
    "DocumentAnalysisMaterial",
    "DocumentAnalysisMaterialObject",
    "DocumentAnalysisRequest",
    "DocumentBulkUploadFile",
    "DocumentBulkUploadManifest",
    "DocumentBulkUploadResponse",
    "DocumentBulkUploadStatus",
    "DocumentBulkUploadStatusPhase",
    "DocumentCatalogue",
    "DocumentContentQuery",
    "DocumentDeletion",
    "DocumentExcerpt",
    "DocumentExtensions",
    "DocumentIngestionStatus",
    "DocumentQuery",
    "DocumentType",
    "DocumentUploadManifest",
    "DocumentUploadOptions",
    "DocumentUploadOptionsKnowledgeRootKind",
    "DocumentUploadResponse",
    "DocumentUploadStatus",
    "DocumentUploadStatusPhase",
    "DraftBuyingSpaceSellerAgentOutreachRequest",
    "DraftBuyingSpaceSellerAgentOutreachRequestMessagesItem",
    "EditKnowledgeContent",
    "Error",
    "ErrorError",
    "ExecutionReference",
    "ImageUpload",
    "ImageUploadAgent",
    "ImageUploadCredentials",
    "ImageUploadState",
    "IngestionJob",
    "IngestionSourceType",
    "IntegrationApp",
    "IntegrationAppAuthType",
    "IntegrationAppList",
    "IntegrationAppRequest",
    "IntegrationCredentialField",
    "IntegrationCredentialInput",
    "IntegrationCredentialInputValues",
    "IntegrationCredentialMethod",
    "IntegrationCredentialOption",
    "IntegrationSetupAccount",
    "IntegrationSetupAccountList",
    "InvitationEmailDeliveryStatus",
    "InvitationStatus",
    "Knowledge",
    "KnowledgeBindingType0",
    "KnowledgeBindingType0Kind",
    "KnowledgeBindingType1",
    "KnowledgeBindingType1Kind",
    "KnowledgeCatalogue",
    "KnowledgeChange",
    "KnowledgeContent",
    "KnowledgeContentKind",
    "KnowledgeCreatedByKind",
    "KnowledgeExcerpt",
    "KnowledgeFileRef",
    "KnowledgeFileRole",
    "KnowledgeHistory",
    "KnowledgeLinkTargetType",
    "KnowledgeNodeKind",
    "KnowledgeObject",
    "KnowledgeProcessing",
    "KnowledgeProcessingStatus",
    "KnowledgeQuery",
    "KnowledgeRecordKind",
    "KnowledgeRelationship",
    "KnowledgeReplacement",
    "KnowledgeRootKind",
    "KnowledgeScope",
    "KnowledgeShare",
    "KnowledgeShareObject",
    "KnowledgeSharingDecision",
    "KnowledgeSharingDecisionDecision",
    "KnowledgeSourceClaimKind",
    "KnowledgeSourceRef",
    "KnowledgeSourceRefMetadata",
    "KnowledgeSourceType",
    "KnowledgeVersion",
    "KnowledgeVersionFile",
    "KnowledgeVersionFileObject",
    "KnowledgeVersionObject",
    "KnowledgeVersionStructuredData",
    "KnowledgeVersionSummary",
    "KnowledgeVisibility",
    "LinkCustomerConversationBody",
    "ListCustomerRecordsKind",
    "MailboxActivation",
    "MailboxActivationChange",
    "MailboxActivationChangeAction",
    "MailboxActivationInput",
    "MailboxActivationList",
    "MailboxActivationState",
    "MailboxAttachment",
    "MailboxInquiry",
    "MailboxInquiryChange",
    "MailboxInquiryChangeAction",
    "MailboxInquiryDetail",
    "MailboxInquiryList",
    "MailboxInquiryState",
    "MailboxMessage",
    "MailboxNotificationDestination",
    "MailboxTarget",
    "MailboxTargetProvider",
    "MarketplaceBusinessEmailCandidate",
    "MarketplaceBusinessEmailCandidateObject",
    "MarketplaceBusinessEmailCandidateRecipientKind",
    "MarketplaceProductOfferingAttachment",
    "MarketplaceProductOfferingAttachmentKind",
    "MarketplaceProductOfferingInput",
    "MarketplaceProductOfferingInputKind",
    "MarketplaceServiceOfferingAttachment",
    "MarketplaceServiceOfferingAttachmentKind",
    "MarketplaceServiceOfferingInput",
    "MarketplaceServiceOfferingInputKind",
    "NetworkAccess",
    "NetworkAccessRequirement",
    "NetworkLiveHandler",
    "NetworkLiveHandlerOutputSchema",
    "NetworkMedia",
    "NetworkMediaContentType",
    "NetworkPage",
    "NetworkPageKind",
    "NetworkSharingRule",
    "NetworkTool",
    "OperationReference",
    "PendingRequestType0",
    "PendingRequestType0Kind",
    "PendingRequestType1",
    "PendingRequestType1Kind",
    "PendingRequestType2",
    "PendingRequestType2Kind",
    "PersonalPreferences",
    "PersonalPreferencesPrimaryGoal",
    "PlanItem",
    "PlanItemKind",
    "PlanItemMetadata",
    "PlanItemStatus",
    "ProductSearchCacheMetadata",
    "ProductSearchCacheMode",
    "ProductSearchCacheStatus",
    "ProductSearchCondition",
    "ProductSearchItem",
    "ProductSearchLinkKind",
    "ProductSearchMoney",
    "ProductSearchOffer",
    "ProductSearchOffersRequest",
    "ProductSearchOffersResponse",
    "ProductSearchOffersResponseObject",
    "ProductSearchOffersResponseProvider",
    "ProductSearchRequest",
    "ProductSearchResponse",
    "ProductSearchResponseObject",
    "ProductSearchResponseProvider",
    "ProductSearchSort",
    "ProviderPermissions",
    "ProviderPermissionsStatus",
    "ReceivedKnowledgeContent",
    "ReceivedKnowledgeContentObject",
    "ReceivedKnowledgeShare",
    "ReceivedKnowledgeShareObject",
    "ReceivedKnowledgeSharePage",
    "ReceivedKnowledgeSharePageObject",
    "ReceivedKnowledgeShareQuery",
    "RecordMarketplaceBusinessEmailCandidateRequest",
    "RecordMarketplaceBusinessEmailCandidateRequestRecipientKind",
    "RecoverResourceAccess",
    "RecoveryCandidate",
    "RecoveryCandidateList",
    "RecoveryResourceKind",
    "RegionalContext",
    "RegisterPrivateCode",
    "ReplaceIntegrationCredentials",
    "ReplaceIntegrationCredentialsValues",
    "ReplaceKnowledgeContent",
    "ReportTeachingObservation",
    "ResourceAccess",
    "ResourceAccessContextKind",
    "ResourceAccessLevel",
    "ResourceGrant",
    "RestoreAgentRevision",
    "RestoreKnowledgeContent",
    "RunnerCredential",
    "RunnerEnrollment",
    "RunnerSession",
    "RunnerSessionProtocolVersion",
    "SaveAccessGroup",
    "SaveAgentDraft",
    "SaveCustomerRecord",
    "SaveCustomerRecordKind",
    "SaveSourceMaintenance",
    "SaveSourceMaintenanceMode",
    "SearchCatalogue",
    "SearchRequest",
    "SearchRequestResultTypesItem",
    "SearchResult",
    "SearchResultResultType",
    "SendTeachingMessage",
    "SessionAgentParticipant",
    "SessionContextCatalogue",
    "SessionContextQuery",
    "SessionHumanParticipant",
    "SessionLayer",
    "SessionMessage",
    "SessionMessageActorKind",
    "SessionMessageAttachment",
    "SessionMessageAttachmentObject",
    "SessionMessageCatalogue",
    "SessionMessageExternalEmailDeliveryStatus",
    "SessionMessageMetadata",
    "SessionMessageObject",
    "SessionMessageQuery",
    "SessionMessageQueryLayer",
    "SessionMessageType",
    "SessionParticipantRole",
    "SessionParticipants",
    "SessionPrivateChatSummary",
    "SessionPrivateChatSummaryObject",
    "SetResourceAccess",
    "Setup",
    "SetupAuthorization",
    "SetupCallback",
    "SetupPreferences",
    "SetupReconnectMethod",
    "SetupRequest",
    "SetupStatus",
    "SharedKnowledgeVersion",
    "SharedKnowledgeVersionObject",
    "SkippedFileInfo",
    "SourceItem",
    "SourceMaintenance",
    "SourceMaintenanceMode",
    "SourceMaintenanceState",
    "SourceSelection",
    "SourceSelectionKind",
    "SourceSelectionPreview",
    "SourceSelectionRequest",
    "StartTeachingConversation",
    "StartTeachingConversationMode",
    "TeachingChange",
    "TeachingChangeKind",
    "TeachingConversation",
    "TeachingConversationList",
    "TeachingConversationMode",
    "TeachingMessage",
    "TeachingMessageRole",
    "TeachingObservation",
    "TeachingObservationList",
    "TeachingProposal",
    "TeachingProposalStatus",
    "TeachingQuestion",
    "TeachingQuestionChoicesItem",
    "TeachingTurn",
    "TradeBirdPalette",
    "TradeSession",
    "TradeSessionDetailed",
    "TradeSessionDetailedBuyingSpace",
    "TradeSessionDetailedCounterparty",
    "TradeSessionDetailedMyRole",
    "TradeSessionObject",
    "TradeSessionSummary",
    "TradeSessionSummaryActorKind",
    "TradeSessionSummaryBuyingSpace",
    "TradeSessionSummaryCounterparty",
    "TradeSessionSummaryLatestMessageType0",
    "TradeSessionSummaryMarketplaceCompanyType0",
    "TradeSessionSummaryObject",
    "TradeSessionWorkspace",
    "TradeSessionWorkspaceObject",
    "UnpublishAgent",
    "UpdateBuyingSpaceRequest",
    "UpdateBuyingSpaceStatusRequest",
    "UpdateDocumentRequest",
    "UpdateDocumentRequestExtensions",
    "UpdateKnowledgeRequest",
    "UploadWorkspaceDocumentBody",
    "UploadWorkspaceDocumentsBulkBody",
    "WorkReference",
    "WorkScratchpad",
    "WorkScratchpadUpdate",
    "WorkScratchpadValues",
)
