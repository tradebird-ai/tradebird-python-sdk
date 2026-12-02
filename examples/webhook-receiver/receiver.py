"""Verify, persist and acknowledge events; process the durable inbox separately."""

from __future__ import annotations

import json
import os
import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from uuid import UUID

from fastapi import FastAPI, HTTPException, Request, Response
from standardwebhooks.webhooks import Webhook, WebhookVerificationError

from tradebird_sdk import Client

DATABASE = Path(os.environ.get("WEBHOOK_INBOX", "webhook-inbox.sqlite3"))
app = FastAPI()


@contextmanager
def connect() -> Iterator[sqlite3.Connection]:
    db = sqlite3.connect(DATABASE)
    db.execute(
        "CREATE TABLE IF NOT EXISTS inbox (id TEXT PRIMARY KEY, payload TEXT NOT NULL, processed INTEGER NOT NULL DEFAULT 0)"
    )
    try:
        with db:
            yield db
    finally:
        db.close()


@app.post("/events")
async def receive(request: Request) -> Response:
    # Verify the original bytes, before parsing or reserializing JSON.
    raw = bytearray()
    async for chunk in request.stream():
        raw.extend(chunk)
        if len(raw) > 16384:
            raise HTTPException(413, "Event too large")
    try:
        event = Webhook(os.environ["TRADEBIRD_WEBHOOK_SECRET"]).verify(
            bytes(raw), dict(request.headers)
        )
    except (WebhookVerificationError, ValueError, UnicodeError) as exc:
        raise HTTPException(400, "Invalid signature or timestamp") from exc
    if not isinstance(event, dict):
        raise HTTPException(400, "Invalid event")
    if (
        event.get("id") != request.headers.get("webhook-id")
        or event.get("tenant_id") != os.environ["TRADEBIRD_TENANT_ID"]
    ):
        raise HTTPException(400, "Unexpected event")
    if event.get("schema_version") != 1:
        raise HTTPException(400, "Unsupported event version")
    # Commit before acknowledging. A lost acknowledgement causes a harmless duplicate.
    with connect() as db:
        db.execute(
            "INSERT OR IGNORE INTO inbox(id,payload) VALUES(?,?)",
            (event["id"], bytes(raw).decode("utf-8")),
        )
    return Response(status_code=204)


def process_pending(client: Client) -> int:
    """Run from a scheduled worker. Failed reads stay pending for the next run."""
    count = 0
    with connect() as db:
        rows = db.execute(
            "SELECT id,payload FROM inbox WHERE processed=0 ORDER BY rowid LIMIT 100"
        ).fetchall()
    for event_id, raw in rows:
        event = json.loads(raw)
        if event["type"] in ("trade_session.inquiry_received", "trade_session.message_received"):
            # Current API authority controls this read; a signed event grants no access.
            client.access.get_trade_session(UUID(event["data"]["session_id"]))
        elif event["type"] == "work.input_required":
            client.agent_runs.get(UUID(event["data"]["work_id"]))
        # Put application-specific processing here. Use event_id as its idempotency
        # key or commit the effect and processed flag in one application transaction.
        # Do not send a reply or approve work merely because an event arrived.
        with connect() as db:
            db.execute("UPDATE inbox SET processed=1 WHERE id=?", (event_id,))
        count += 1
    return count
