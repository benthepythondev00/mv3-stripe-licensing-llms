# Quickstart and Production Deployment

> You can typecheck, test, and load the unpacked Manifest V3 extension locally in under 5 minutes on Node 22+, then provision Stripe Products, Payment Links, and Webhooks in one command and deploy the zero-dependency licensing server via Docker.

Snapshot date: 2026-12-17.

## Prerequisites

- Node.js 22+ (`@types/node ^22.10.0`, native TypeScript type stripping)
- A Stripe account (for direct Payment Links and webhooks)
- Docker (optional, for deploying the licensing server)
- A Google Cloud Desktop OAuth client with Chrome Web Store API enabled (for automated CWS API v2 publishing)

## 1. Local build and test (5 minutes)

After downloading and unzipping the starter kit from [Gumroad (`hwrbbv`)](https://benthepythondev.gumroad.com/l/hwrbbv):

```bash
npm install
npm run typecheck
npm test
npm run build:extension
```

Load `extension/dist` as an unpacked extension in `chrome://extensions` with Developer mode enabled.

## 2. Run the licensing server locally

```bash
cp .env.example .env
# Set STRIPE_WEBHOOK_SECRET and LICENSE_PEPPER
npm run server:dev
curl http://127.0.0.1:8787/health
```

Expected response: `{"ok":true,"service":"mv3-stripe-licensing"}`.

## 3. Provision Stripe Products, Payment Links, and Webhook

```bash
STRIPE_SECRET_KEY=sk_live_... \
PUBLIC_BASE_URL=https://api.yourdomain.com \
STRIPE_PRODUCT_NAME="Your Extension Pro" \
MONTHLY_PRICE_CENTS=499 \
LIFETIME_PRICE_CENTS=2900 \
npm run stripe:setup
```

Copy the returned `monthlyPaymentLink` and `lifetimePaymentLink` into `extension/src/shared/config.ts`, and save the webhook signing secret to `STRIPE_WEBHOOK_SECRET` in `.env` (`chmod 600 .env`).

## 4. Deploy the licensing server with Docker

```bash
docker build -f server/Dockerfile -t mv3-license-server .
docker run -d --name mv3-license-server \
  -p 8787:8787 \
  --env-file .env \
  -v $(pwd)/data:/app/data \
  mv3-license-server
```

## 5. Enable Chrome Web Store API v2 GitHub Actions CI

1. Enable the Chrome Web Store API in Google Cloud Console and create a Desktop OAuth client.
2. Authorize with scope `https://www.googleapis.com/auth/chromewebstore` and save the refresh token.
3. Add `CWS_CLIENT_ID`, `CWS_CLIENT_SECRET`, `CWS_REFRESH_TOKEN`, `CWS_PUBLISHER_ID`, and `CWS_ITEM_ID` to your GitHub repository secrets.
4. Copy `cws/.github/workflows/release-cws.yml` to `.github/workflows/release-cws.yml` and push a version tag (such as `v1.0.1`) to build, test, upload via API v2, and submit automatically.
