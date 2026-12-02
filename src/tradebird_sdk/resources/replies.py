from __future__ import annotations

from uuid import UUID

from .._transport import acall, call
from ..generated.business.api.default import (
    decide_reply,
    download_shared_attachment,
    get_reply,
    prepare_reply,
)
from ..generated.business.client import Client as TransportClient
from ..generated.business.models.prepare_reply import PrepareReply
from ..generated.business.models.reply_decision import ReplyDecision
from ..generated.business.models.reply_proposal import ReplyProposal
from ..generated.business.types import File


class Replies:
    def __init__(self, client: TransportClient) -> None:
        self._client = client

    def download_attachment(self, id: UUID, attachment_id: UUID) -> bytes:
        result = call(
            lambda: download_shared_attachment.sync_detailed(
                client=self._client, id=id, attachment_id=attachment_id
            ),
            File,
            retry=True,
        )
        return result.payload.read()

    def prepare(self, configuration: PrepareReply) -> ReplyProposal:
        return call(
            lambda: prepare_reply.sync_detailed(client=self._client, body=configuration),
            ReplyProposal,
            retry=True,
        )

    def get(self, id: UUID) -> ReplyProposal:
        return call(
            lambda: get_reply.sync_detailed(client=self._client, id=id), ReplyProposal, retry=True
        )

    def decide(self, id: UUID, configuration: ReplyDecision) -> ReplyProposal:
        return call(
            lambda: decide_reply.sync_detailed(client=self._client, id=id, body=configuration),
            ReplyProposal,
            retry=True,
        )


class AsyncReplies:
    def __init__(self, client: TransportClient) -> None:
        self._client = client

    async def download_attachment(self, id: UUID, attachment_id: UUID) -> bytes:
        result = await acall(
            lambda: download_shared_attachment.asyncio_detailed(
                client=self._client, id=id, attachment_id=attachment_id
            ),
            File,
            retry=True,
        )
        return result.payload.read()

    async def prepare(self, configuration: PrepareReply) -> ReplyProposal:
        return await acall(
            lambda: prepare_reply.asyncio_detailed(client=self._client, body=configuration),
            ReplyProposal,
            retry=True,
        )

    async def get(self, id: UUID) -> ReplyProposal:
        return await acall(
            lambda: get_reply.asyncio_detailed(client=self._client, id=id),
            ReplyProposal,
            retry=True,
        )

    async def decide(self, id: UUID, configuration: ReplyDecision) -> ReplyProposal:
        return await acall(
            lambda: decide_reply.asyncio_detailed(client=self._client, id=id, body=configuration),
            ReplyProposal,
            retry=True,
        )
