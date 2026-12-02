"""Proof-bound lifecycle receipts, independent of account credentials."""

from __future__ import annotations

from .._transport import acall, call
from ..generated.access.api.default import get_account_deletion_status
from ..generated.access.client import Client as AccessTransport
from ..generated.access.models.account_deletion_receipt import AccountDeletionReceipt
from ..generated.access.models.account_deletion_status_proof import AccountDeletionStatusProof


class Receipts:
    def __init__(self, client: AccessTransport) -> None:
        self._client = client

    def account_deletion(self, status_token: str) -> AccountDeletionReceipt:
        """Read an exact receipt until expiry; never authenticates or deletes an account."""
        return call(
            lambda: get_account_deletion_status.sync_detailed(
                client=self._client, body=AccountDeletionStatusProof(status_token=status_token)
            ),
            AccountDeletionReceipt,
            retry=True,
        )


class AsyncReceipts:
    def __init__(self, client: AccessTransport) -> None:
        self._client = client

    async def account_deletion(self, status_token: str) -> AccountDeletionReceipt:
        """Read an exact receipt until expiry; never authenticates or deletes an account."""
        return await acall(
            lambda: get_account_deletion_status.asyncio_detailed(
                client=self._client, body=AccountDeletionStatusProof(status_token=status_token)
            ),
            AccountDeletionReceipt,
            retry=True,
        )
