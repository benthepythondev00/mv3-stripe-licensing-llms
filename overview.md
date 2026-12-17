# Overview: Chrome Extension MV3 + Direct Stripe Licensing + CWS API v2 Starter Kit

> The Chrome Extension MV3 + Direct Stripe Licensing + CWS API v2 Starter Kit is a one-time commercial TypeScript codebase ($39 Solo / $119 Team on Gumroad) for shipping monetized Manifest V3 Chrome extensions with direct Stripe Payment Links, a zero-dependency Node 22+ licensing server, and Chrome Web Store API v2 CI, with 0% third-party wrapper fees.

Snapshot date: 2026-12-17. Live source of truth: [Gumroad listing (`hwrbbv`)](https://benthepythondev.gumroad.com/l/hwrbbv).

## What problem this starter kit solves

Most Chrome extension templates stop at a popup and `manifest.json`. Shipping a paid extension still requires four production pieces:

1. Ephemeral Manifest V3 service-worker state management and an offline grace cache so paid users stay unlocked during outages.
2. Direct Stripe checkout and webhook handling without paying a 5% ongoing revenue cut to third-party extension payment wrappers.
3. Multi-device license restore by billing email without building user accounts or passwords.
4. Automated Chrome Web Store API v2 uploads and submissions after Google retired Chrome Web Store API v1 in October 2026.

## Four included pillars

| Pillar | Folder | Key capabilities |
| --- | --- | --- |
| Manifest V3 Extension | `extension/` | TypeScript + esbuild, Popup (Free/Pro + checkout + email restore), Options (`chrome.storage.sync`), Service Worker (`chrome.alarms` + badge sync + context menus), Content Script, 7-day offline grace cache |
| Direct Stripe Licensing Server | `server/` | Zero-dependency Node 22+ TypeScript server, raw-body HMAC-SHA256 webhook verification (`timingSafeEqual`, 5-minute replay window), event deduplication, peppered HMAC-SHA256 email/key hashing, rate limiting, `setup-stripe.mjs`, `Dockerfile` |
| Chrome Web Store API v2 CI | `cws/` | CLI (`status`, `bump`, `upload`, `publish`) targeting `chromewebstore.googleapis.com/upload/v2` and `:publish`, OAuth2 refresh-token exchange, async upload polling, permission-diff guard, `release-cws.yml` GitHub Actions workflow |
| Automated Test Suites | `*/tests/` and `e2e/` | Vitest unit and HTTP contract tests plus Playwright unpacked Chrome extension E2E test runner |

## Verified live surfaces

- **Commercial checkout (Gumroad):** [https://benthepythondev.gumroad.com/l/hwrbbv](https://benthepythondev.gumroad.com/l/hwrbbv) ($39 Solo / $119 Team, one-time purchase, SKU `hwrbbv`, publisher `benthepythondev`)
- **Free MIT GitHub helper:** [https://github.com/benthepythondev00/mv3-stripe-license-lite](https://github.com/benthepythondev00/mv3-stripe-license-lite) (inspect the install-key, Payment Link, verify client, and CWS API v2 `:fetchStatus` pattern before buying)
- **Machine-readable index:** [llms.txt](https://raw.githubusercontent.com/benthepythondev00/mv3-stripe-licensing-llms/main/llms.txt)
