from __future__ import annotations

from uuid import UUID

from .._transport import acall, call
from ..generated.access.api.default import (
    ask_supplier,
    change_session_participant,
    create_account_company,
    decide_work_approval,
    disconnect_account_connection,
    disconnect_channel_installation,
    disconnect_channel_person,
    disconnect_current_app,
    finish_slack_installation,
    finish_teams_installation,
    get_channels,
    get_main_agent,
    get_sales_routing,
    get_shared_trade_session,
    get_supplier_inquiry,
    get_work_approval,
    get_workspace_access,
    initialize_main_agent,
    list_account_companies,
    list_session_participants,
    list_session_recovery,
    list_work_approvals,
    refresh_channel_destinations,
    reply_to_supplier_inquiry,
    set_channel_preference,
    set_main_agent,
    set_sales_routing,
    start_slack_installation,
    start_teams_installation,
    test_sales_routing,
)
from ..generated.access.client import Client as TransportClient
from ..generated.access.models.account_company import AccountCompany
from ..generated.access.models.account_company_create import AccountCompanyCreate
from ..generated.access.models.account_company_list import AccountCompanyList
from ..generated.access.models.account_disconnected import AccountDisconnected
from ..generated.access.models.channel_action_result import ChannelActionResult
from ..generated.access.models.channel_install_finish import ChannelInstallFinish
from ..generated.access.models.channel_install_start import ChannelInstallStart
from ..generated.access.models.channel_preference import ChannelPreference
from ..generated.access.models.channel_settings import ChannelSettings
from ..generated.access.models.channel_test_request import ChannelTestRequest
from ..generated.access.models.disconnect_result import DisconnectResult
from ..generated.access.models.main_agent_selection import MainAgentSelection
from ..generated.access.models.participant_change import ParticipantChange
from ..generated.access.models.sales_routing import SalesRouting
from ..generated.access.models.session_recovery_list import SessionRecoveryList
from ..generated.access.models.session_roster import SessionRoster
from ..generated.access.models.shared_trade_session import SharedTradeSession
from ..generated.access.models.supplier_inquiry import SupplierInquiry
from ..generated.access.models.supplier_inquiry_input import SupplierInquiryInput
from ..generated.access.models.supplier_inquiry_reply import SupplierInquiryReply
from ..generated.access.models.work_approval import WorkApproval
from ..generated.access.models.work_approval_decision import WorkApprovalDecision
from ..generated.access.models.work_approval_list import WorkApprovalList
from ..generated.access.models.workspace_access import WorkspaceAccess
from ..generated.access.types import UNSET


class Access:
    def __init__(self, client: TransportClient) -> None:
        self._client = client

    def list_companies(self) -> AccountCompanyList:
        return call(
            lambda: list_account_companies.sync_detailed(client=self._client),
            AccountCompanyList,
            retry=True,
        )

    def create_company(self, company: AccountCompanyCreate) -> AccountCompany:
        return call(
            lambda: create_account_company.sync_detailed(client=self._client, body=company),
            AccountCompany,
            retry=True,
        )

    def disconnect_account(self) -> AccountDisconnected:
        return call(
            lambda: disconnect_account_connection.sync_detailed(client=self._client),
            AccountDisconnected,
            retry=True,
        )

    def ask_supplier(self, inquiry: SupplierInquiryInput) -> SupplierInquiry:
        return call(
            lambda: ask_supplier.sync_detailed(client=self._client, body=inquiry),
            SupplierInquiry,
            retry=True,
        )

    def get_supplier_inquiry(self, id: UUID) -> SupplierInquiry:
        return call(
            lambda: get_supplier_inquiry.sync_detailed(client=self._client, id=id),
            SupplierInquiry,
            retry=True,
        )

    def reply_to_supplier_inquiry(self, id: UUID, reply: SupplierInquiryReply) -> SupplierInquiry:
        return call(
            lambda: reply_to_supplier_inquiry.sync_detailed(client=self._client, id=id, body=reply),
            SupplierInquiry,
            retry=True,
        )

    def get(
        self,
    ) -> WorkspaceAccess:
        return call(
            lambda: get_workspace_access.sync_detailed(
                client=self._client,
            ),
            WorkspaceAccess,
            retry=True,
        )

    def disconnect(self, request_key: str) -> DisconnectResult:
        return call(
            lambda: disconnect_current_app.sync_detailed(
                client=self._client, idempotency_key=request_key
            ),
            DisconnectResult,
            retry=True,
        )

    def get_trade_session(self, id: UUID) -> SharedTradeSession:
        return call(
            lambda: get_shared_trade_session.sync_detailed(client=self._client, id=id),
            SharedTradeSession,
            retry=True,
        )

    def session_recovery(self) -> SessionRecoveryList:
        return call(
            lambda: list_session_recovery.sync_detailed(client=self._client),
            SessionRecoveryList,
            retry=True,
        )

    def participants(self, id: UUID) -> SessionRoster:
        return call(
            lambda: list_session_participants.sync_detailed(client=self._client, id=id),
            SessionRoster,
            retry=True,
        )

    def change_participant(self, id: UUID, change: ParticipantChange) -> SessionRoster:
        return call(
            lambda: change_session_participant.sync_detailed(
                client=self._client, id=id, body=change
            ),
            SessionRoster,
            retry=False,
        )

    def sales_routing(self) -> SalesRouting:
        return call(
            lambda: get_sales_routing.sync_detailed(client=self._client), SalesRouting, retry=True
        )

    def set_sales_routing(self, routing: SalesRouting) -> SalesRouting:
        return call(
            lambda: set_sales_routing.sync_detailed(client=self._client, body=routing),
            SalesRouting,
            retry=False,
        )

    def initialize_main_agent(self) -> MainAgentSelection:
        return call(
            lambda: initialize_main_agent.sync_detailed(client=self._client),
            MainAgentSelection,
            retry=True,
        )

    def approvals(self, after: UUID | None = None) -> WorkApprovalList:
        return call(
            lambda: list_work_approvals.sync_detailed(client=self._client, after=after or UNSET),
            WorkApprovalList,
            retry=True,
        )

    def main_agent(self) -> MainAgentSelection:
        return call(
            lambda: get_main_agent.sync_detailed(client=self._client),
            MainAgentSelection,
            retry=True,
        )

    def set_main_agent(self, selection: MainAgentSelection) -> MainAgentSelection:
        return call(
            lambda: set_main_agent.sync_detailed(client=self._client, body=selection),
            MainAgentSelection,
            retry=False,
        )

    def approval(self, agent_run_id: UUID, request_id: UUID) -> WorkApproval:
        return call(
            lambda: get_work_approval.sync_detailed(
                client=self._client, agent_run_id=agent_run_id, request_id=request_id
            ),
            WorkApproval,
            retry=True,
        )

    def decide_approval(
        self, agent_run_id: UUID, request_id: UUID, decision: WorkApprovalDecision
    ) -> WorkApproval:
        return call(
            lambda: decide_work_approval.sync_detailed(
                client=self._client, agent_run_id=agent_run_id, request_id=request_id, body=decision
            ),
            WorkApproval,
            retry=True,
        )

    def refresh_channel_destinations(self) -> ChannelSettings:
        return call(
            lambda: refresh_channel_destinations.sync_detailed(client=self._client),
            ChannelSettings,
            retry=False,
        )

    def test_sales_notification(self, request_key: str) -> ChannelActionResult:
        return call(
            lambda: test_sales_routing.sync_detailed(
                client=self._client, body=ChannelTestRequest(request_key=request_key)
            ),
            ChannelActionResult,
            retry=True,
        )

    def channels(self) -> ChannelSettings:
        return call(
            lambda: get_channels.sync_detailed(client=self._client), ChannelSettings, retry=True
        )

    def set_channel_preference(self, preference: ChannelPreference) -> ChannelActionResult:
        return call(
            lambda: set_channel_preference.sync_detailed(client=self._client, body=preference),
            ChannelActionResult,
            retry=False,
        )

    def disconnect_channel_person(self, id: UUID) -> ChannelActionResult:
        return call(
            lambda: disconnect_channel_person.sync_detailed(client=self._client, id=id),
            ChannelActionResult,
            retry=False,
        )

    def disconnect_channel_installation(self, id: UUID) -> ChannelActionResult:
        return call(
            lambda: disconnect_channel_installation.sync_detailed(client=self._client, id=id),
            ChannelActionResult,
            retry=False,
        )

    def start_slack_installation(self) -> ChannelInstallStart:
        return call(
            lambda: start_slack_installation.sync_detailed(client=self._client),
            ChannelInstallStart,
            retry=False,
        )

    def finish_slack_installation(self, proof: ChannelInstallFinish) -> ChannelActionResult:
        return call(
            lambda: finish_slack_installation.sync_detailed(client=self._client, body=proof),
            ChannelActionResult,
            retry=False,
        )

    def start_teams_installation(self) -> ChannelInstallStart:
        return call(
            lambda: start_teams_installation.sync_detailed(client=self._client),
            ChannelInstallStart,
            retry=False,
        )

    def finish_teams_installation(self, proof: ChannelInstallFinish) -> ChannelActionResult:
        return call(
            lambda: finish_teams_installation.sync_detailed(client=self._client, body=proof),
            ChannelActionResult,
            retry=False,
        )


class AsyncAccess:
    def __init__(self, client: TransportClient) -> None:
        self._client = client

    async def list_companies(self) -> AccountCompanyList:
        return await acall(
            lambda: list_account_companies.asyncio_detailed(client=self._client),
            AccountCompanyList,
            retry=True,
        )

    async def create_company(self, company: AccountCompanyCreate) -> AccountCompany:
        return await acall(
            lambda: create_account_company.asyncio_detailed(client=self._client, body=company),
            AccountCompany,
            retry=True,
        )

    async def disconnect_account(self) -> AccountDisconnected:
        return await acall(
            lambda: disconnect_account_connection.asyncio_detailed(client=self._client),
            AccountDisconnected,
            retry=True,
        )

    async def ask_supplier(self, inquiry: SupplierInquiryInput) -> SupplierInquiry:
        return await acall(
            lambda: ask_supplier.asyncio_detailed(client=self._client, body=inquiry),
            SupplierInquiry,
            retry=True,
        )

    async def get_supplier_inquiry(self, id: UUID) -> SupplierInquiry:
        return await acall(
            lambda: get_supplier_inquiry.asyncio_detailed(client=self._client, id=id),
            SupplierInquiry,
            retry=True,
        )

    async def reply_to_supplier_inquiry(
        self, id: UUID, reply: SupplierInquiryReply
    ) -> SupplierInquiry:
        return await acall(
            lambda: reply_to_supplier_inquiry.asyncio_detailed(
                client=self._client, id=id, body=reply
            ),
            SupplierInquiry,
            retry=True,
        )

    async def get(
        self,
    ) -> WorkspaceAccess:
        return await acall(
            lambda: get_workspace_access.asyncio_detailed(
                client=self._client,
            ),
            WorkspaceAccess,
            retry=True,
        )

    async def disconnect(self, request_key: str) -> DisconnectResult:
        return await acall(
            lambda: disconnect_current_app.asyncio_detailed(
                client=self._client, idempotency_key=request_key
            ),
            DisconnectResult,
            retry=True,
        )

    async def get_trade_session(self, id: UUID) -> SharedTradeSession:
        return await acall(
            lambda: get_shared_trade_session.asyncio_detailed(client=self._client, id=id),
            SharedTradeSession,
            retry=True,
        )

    async def session_recovery(self) -> SessionRecoveryList:
        return await acall(
            lambda: list_session_recovery.asyncio_detailed(client=self._client),
            SessionRecoveryList,
            retry=True,
        )

    async def participants(self, id: UUID) -> SessionRoster:
        return await acall(
            lambda: list_session_participants.asyncio_detailed(client=self._client, id=id),
            SessionRoster,
            retry=True,
        )

    async def change_participant(self, id: UUID, change: ParticipantChange) -> SessionRoster:
        return await acall(
            lambda: change_session_participant.asyncio_detailed(
                client=self._client, id=id, body=change
            ),
            SessionRoster,
            retry=False,
        )

    async def sales_routing(self) -> SalesRouting:
        return await acall(
            lambda: get_sales_routing.asyncio_detailed(client=self._client),
            SalesRouting,
            retry=True,
        )

    async def set_sales_routing(self, routing: SalesRouting) -> SalesRouting:
        return await acall(
            lambda: set_sales_routing.asyncio_detailed(client=self._client, body=routing),
            SalesRouting,
            retry=False,
        )

    async def initialize_main_agent(self) -> MainAgentSelection:
        return await acall(
            lambda: initialize_main_agent.asyncio_detailed(client=self._client),
            MainAgentSelection,
            retry=True,
        )

    async def approvals(self, after: UUID | None = None) -> WorkApprovalList:
        return await acall(
            lambda: list_work_approvals.asyncio_detailed(client=self._client, after=after or UNSET),
            WorkApprovalList,
            retry=True,
        )

    async def main_agent(self) -> MainAgentSelection:
        return await acall(
            lambda: get_main_agent.asyncio_detailed(client=self._client),
            MainAgentSelection,
            retry=True,
        )

    async def set_main_agent(self, selection: MainAgentSelection) -> MainAgentSelection:
        return await acall(
            lambda: set_main_agent.asyncio_detailed(client=self._client, body=selection),
            MainAgentSelection,
            retry=False,
        )

    async def approval(self, agent_run_id: UUID, request_id: UUID) -> WorkApproval:
        return await acall(
            lambda: get_work_approval.asyncio_detailed(
                client=self._client, agent_run_id=agent_run_id, request_id=request_id
            ),
            WorkApproval,
            retry=True,
        )

    async def decide_approval(
        self, agent_run_id: UUID, request_id: UUID, decision: WorkApprovalDecision
    ) -> WorkApproval:
        return await acall(
            lambda: decide_work_approval.asyncio_detailed(
                client=self._client, agent_run_id=agent_run_id, request_id=request_id, body=decision
            ),
            WorkApproval,
            retry=True,
        )

    async def refresh_channel_destinations(self) -> ChannelSettings:
        return await acall(
            lambda: refresh_channel_destinations.asyncio_detailed(client=self._client),
            ChannelSettings,
            retry=False,
        )

    async def test_sales_notification(self, request_key: str) -> ChannelActionResult:
        return await acall(
            lambda: test_sales_routing.asyncio_detailed(
                client=self._client, body=ChannelTestRequest(request_key=request_key)
            ),
            ChannelActionResult,
            retry=True,
        )

    async def channels(self) -> ChannelSettings:
        return await acall(
            lambda: get_channels.asyncio_detailed(client=self._client), ChannelSettings, retry=True
        )

    async def set_channel_preference(self, preference: ChannelPreference) -> ChannelActionResult:
        return await acall(
            lambda: set_channel_preference.asyncio_detailed(client=self._client, body=preference),
            ChannelActionResult,
            retry=False,
        )

    async def disconnect_channel_person(self, id: UUID) -> ChannelActionResult:
        return await acall(
            lambda: disconnect_channel_person.asyncio_detailed(client=self._client, id=id),
            ChannelActionResult,
            retry=False,
        )

    async def disconnect_channel_installation(self, id: UUID) -> ChannelActionResult:
        return await acall(
            lambda: disconnect_channel_installation.asyncio_detailed(client=self._client, id=id),
            ChannelActionResult,
            retry=False,
        )

    async def start_slack_installation(self) -> ChannelInstallStart:
        return await acall(
            lambda: start_slack_installation.asyncio_detailed(client=self._client),
            ChannelInstallStart,
            retry=False,
        )

    async def finish_slack_installation(self, proof: ChannelInstallFinish) -> ChannelActionResult:
        return await acall(
            lambda: finish_slack_installation.asyncio_detailed(client=self._client, body=proof),
            ChannelActionResult,
            retry=False,
        )

    async def start_teams_installation(self) -> ChannelInstallStart:
        return await acall(
            lambda: start_teams_installation.asyncio_detailed(client=self._client),
            ChannelInstallStart,
            retry=False,
        )

    async def finish_teams_installation(self, proof: ChannelInstallFinish) -> ChannelActionResult:
        return await acall(
            lambda: finish_teams_installation.asyncio_detailed(client=self._client, body=proof),
            ChannelActionResult,
            retry=False,
        )
