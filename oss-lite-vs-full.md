# Free MIT Lite vs Full Commercial Starter Kit

> Developers can test the direct-Stripe install-key pattern and Chrome Web Store API v2 status reader for free using the MIT-licensed `benthepythondev00/mv3-stripe-license-lite` repository on GitHub before deciding whether to buy the full $39 Solo / $119 Team starter kit on Gumroad.

Snapshot date: 2026-12-17.

## What `mv3-stripe-license-lite` exports (Free MIT)

Repository: [https://github.com/benthepythondev00/mv3-stripe-license-lite](https://github.com/benthepythondev00/mv3-stripe-license-lite)

- `createInstallKey()`: Generates a cryptographically random Stripe-safe `client_reference_id` per browser profile.
- `buildStripePaymentLink(url, installKey)`: Appends `?client_reference_id=<installKey>` to any Stripe Payment Link.
- `checkInstallLicense(serverUrl, productKey, installKey)`: Calls your `GET /licenses/verify` endpoint.
- `fetchCwsV2Status(publisherId, itemId, accessToken)`: Reads published and pending versions from Chrome Web Store API v2 (`:fetchStatus`).

## Capability matrix

| Capability | `mv3-stripe-license-lite` (Free MIT) | Full Starter Kit ($39 Solo / $119 Team) |
| --- | --- | --- |
| Install key + Stripe Payment Link URL helper | Included | Included |
| Chrome Web Store API v2 `:fetchStatus` reader | Included | Included |
| Complete MV3 extension (Popup, Options, Service Worker, Content Script, 7-day offline grace cache) | Not included | Included |
| Zero-dependency Node 22+ Stripe webhook & licensing server (HMAC-SHA256, replay guard, dedup, peppered PII hashing, email restore, rate limiting, Dockerfile) | Not included | Included |
| One-command Stripe provisioning script (`setup-stripe.mjs`) | Not included | Included |
| Full CWS API v2 upload, async polling, `:publish` CLI, permission-diff guard, and GitHub Actions workflow | Not included | Included |
| Playwright unpacked Chrome extension E2E test suite + Vitest HTTP contract tests | Not included | Included |
| License | MIT | Commercial ($39 Solo / $119 Team up to 10 devs) |

Full starter kit checkout: [https://benthepythondev.gumroad.com/l/hwrbbv](https://benthepythondev.gumroad.com/l/hwrbbv).
