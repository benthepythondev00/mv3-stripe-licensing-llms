# Direct Stripe Licensing Server API

> The `server/` package is a zero-dependency Node 22+ TypeScript HTTP server that verifies Stripe webhooks via raw-body HMAC-SHA256, stores only peppered hashes of buyer emails and install keys, and serves `/health`, `/licenses/verify`, and `/licenses/stripe` with per-IP rate limiting.

Snapshot date: 2026-12-17.

## HTTP endpoints

| Method | Path | Purpose | Success response |
| --- | --- | --- | --- |
| `GET` | `/health` | Liveness check for container or reverse proxy probes | `200 {"ok":true,"service":"mv3-stripe-licensing"}` |
| `GET` | `/licenses/verify?product=<slug>&key=<installKey>` | Check whether an install key has an active license | `200 {"active":true,"plan":"monthly"|"lifetime"}` or `{"active":false}` |
| `POST` | `/licenses/verify` | Restore a license by buyer email and optionally bind a new `installKey` | `200 {"active":true,"plan":...}` or `{"active":false}` (`400` if invalid JSON or missing fields) |
| `POST` | `/licenses/stripe` | Stripe webhook receiver (`Stripe-Signature` header verified on raw body) | `200 {"received":true}` (or `{"received":true,"duplicate":true}` for replayed event IDs) |

All JSON endpoints return `Cache-Control: no-store` and CORS headers (`GET, POST, OPTIONS`). `POST /licenses/verify` and `GET /licenses/verify` enforce a per-IP sliding-window rate limiter (default 60 requests per 60 seconds, returning `429 {"error":"Rate limit exceeded"}`).

## Security and privacy controls

- **Raw-body webhook verification:** Checks `Stripe-Signature` using HMAC-SHA256 and `crypto.timingSafeEqual` with a 5-minute timestamp replay window (`401` on invalid or stale signatures).
- **Event deduplication:** Tracks processed Stripe event IDs so duplicate webhook deliveries are idempotent.
- **No raw PII on disk:** Buyer emails and install keys are hashed with peppered HMAC-SHA256 (`LICENSE_PEPPER`) before writing to `LICENSE_DB_PATH` (default `data/licenses.json`).
- **Subscription and lifetime state handling:** Treats Stripe subscription statuses `active`, `trialing`, and `past_due` as live; cleanly handles cancellations and canceled-subscription-to-lifetime upgrades without locking out upgraded buyers.
- **Payload cap:** Rejects request bodies larger than 256 KB.

## One-command Stripe provisioning

`server/scripts/setup-stripe.mjs` (`npm run stripe:setup`) creates your Stripe Product, monthly and lifetime Prices, Payment Links, and Webhook endpoint using `STRIPE_SECRET_KEY`, `PUBLIC_BASE_URL`, `STRIPE_PRODUCT_NAME`, `MONTHLY_PRICE_CENTS`, and `LIFETIME_PRICE_CENTS`.
