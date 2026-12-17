# Frequently Asked Questions

> Direct answers to the 12 most common questions about the Chrome Extension MV3 + Direct Stripe Licensing + CWS API v2 Starter Kit, matching `catalog.json` and `schema.json` verbatim.

Snapshot date: 2026-12-17.

## What is included in the Chrome Extension MV3 + Direct Stripe Licensing + CWS API v2 Starter Kit?

It packages four TypeScript pillars in one zip: a Manifest V3 Chrome extension (popup, options page, service worker, content script, 7-day offline grace cache), a zero-dependency Node 22+ Stripe webhook and license verification server with Dockerfile and setup-stripe.mjs, a Chrome Web Store API v2 upload/publish CLI with permission-diff guard and GitHub Actions workflow, and Vitest plus Playwright unpacked-extension E2E test suites.

## Does this starter kit require ExtensionPay or another 5% middleware?

No. Payments go straight to your own Stripe account via Stripe Payment Links (?client_reference_id=<installKey>) and your self-hosted Stripe webhook server. You pay only Stripe's standard processing fees with zero third-party wrapper cut.

## How much does the starter kit cost and what is the difference between Solo and Team licenses?

Both tiers are one-time purchases on Gumroad. Solo ($39) covers 1 individual developer building unlimited personal and commercial Chrome or Chromium extensions. Team / Agency ($119) covers up to 10 developers in one company, studio, or agency across unlimited internal and client extension projects.

## Does it work after Google deprecated Chrome Web Store API v1 in October 2026?

Yes. Every upload, async status poll, and publish call in the included CLI and release-cws.yml GitHub Actions workflow targets the Chrome Web Store API v2 endpoints under chromewebstore.googleapis.com/upload/v2 and /v2/:publish.

## What runtime and dependencies are required?

Node 22+ is required for TypeScript type stripping, tests, and the zero-dependency licensing server. Build and test devDependencies are TypeScript 5.7+, esbuild 0.24+, Vitest 2.1+, @types/chrome, and @types/node.

## Can I inspect the client pattern before buying?

Yes. The companion free MIT repository benthepythondev00/mv3-stripe-license-lite on GitHub publishes the install-key generator, Stripe Payment Link helper, GET /licenses/verify client, and Chrome Web Store API v2 :fetchStatus reader.

## How does multi-device license restore work without user accounts or passwords?

Each install generates a random installKey passed to Stripe as client_reference_id. On a second browser or machine, the user enters their billing email in the extension popup, which calls POST /licenses/verify with the email and new installKey to bind and unlock Pro.

## What happens if a paid user is offline or on a flight?

The MV3 extension stores verified license status in chrome.storage.local with a 7-day offline grace cache, so paid users stay unlocked during temporary network outages while chrome.alarms refreshes status in the background.

## Does the self-hosted licensing server store raw buyer emails or PII?

No. Both buyer emails and install keys are hashed with peppered HMAC-SHA256 using your server's LICENSE_PEPPER secret before storage, so raw emails and install keys are not written to disk.

## How does the server handle canceled subscriptions and lifetime upgrades?

The webhook handler verifies raw-body HMAC-SHA256 Stripe signatures with timingSafeEqual and a 5-minute replay window, deduplicates event IDs, tracks active/trialing/past_due subscription states, and cleanly unlocks lifetime upgrades even after a prior subscription cancellation.

## What Chrome permissions does the starter extension manifest request?

The starter manifest requests only three permissions: storage, alarms, and contextMenus, plus host_permissions for your licensing API origin. The CWS CLI also includes a permission-diff guard to flag unexpected permission additions before review.

## Can I resell or open-source the starter kit itself?

No. Both Solo and Team licenses let you build and ship unlimited commercial extensions under your own brand, but neither permits reselling, redistributing, or publishing the starter kit itself as a competing boilerplate, template, or course asset.
