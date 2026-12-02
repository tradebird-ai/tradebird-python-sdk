# Receive business events

This small FastAPI example uses the [Standard Webhooks verifier](https://github.com/standard-webhooks/standard-webhooks/tree/main/libraries/python), including its timestamp tolerance. It persists a deduplicated inbox before returning 204, then fetches current records through the independently authorized SDK.

Install `tradebird-sdk`, `fastapi`, `uvicorn` and `standardwebhooks`. While working from source, install this SDK directory instead of the published package. Set `TRADEBIRD_WEBHOOK_SECRET` through your secret store, `TRADEBIRD_TENANT_ID` to the recipient company, and optionally `WEBHOOK_INBOX` to a persistent SQLite file. Never paste the signing secret into an assistant conversation.

Run `uvicorn receiver:app --host 127.0.0.1 --port 8081` behind a public HTTPS reverse proxy or development tunnel. Register its `/events` URL in Tradebird, select events, attach permitted resources, retrieve the one-time secret in the secure browser page, and send a synthetic test before activating.

Call `process_pending(client)` from your worker with a normally authenticated `Client`. Access-token refresh belongs in its token provider. No API credential is inferred from the event. API failures leave the event pending; inspect and retry after correcting access. Unknown additive fields are harmless. Unknown event types are acknowledged and ignored in this example; select newly supported types deliberately.

The SQLite inbox illustrates one durable receiver with one worker. A production receiver should use its normal shared database/job system, bounded concurrency, retention, error monitoring and transactional or idempotent effects. Exactly-once external delivery is not promised. Arrival order is not guaranteed. Retain event IDs for at least the 30-day replay window.

Use the subscription event feed to recover a missed interval. Save `next_cursor` even on an empty page. A 410 cursor response requires fetching current resources and starting a new cursor, rather than assuming no changes occurred. Manual replay resends a fact; it never repeats the original Tradebird action.
