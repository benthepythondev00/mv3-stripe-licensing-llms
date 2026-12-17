# Comparison with Alternatives

> This starter kit sits between bare $19 HTML/JS MV3 templates (which omit billing, tests, and CI) and $149 to $219 multi-platform SaaS bundles, while avoiding ExtensionPay's ongoing 5% transaction cut on top of Stripe.

Snapshot date: 2026-12-17. Competitor pricing and features below are cited from the product's 2026-12-01 listing research snapshot; verify current pricing and terms directly at each vendor before deciding.

## Side-by-side matrix

| Option | Pricing | Third-party tx fee | Chrome Web Store API v2 CI | Tests included | Notes |
| --- | --- | --- | --- | --- | --- |
| MV3 + Direct Stripe + CWS Starter Kit (this product) | $39 Solo / $119 Team one-time | 0% (direct Stripe only) | Included (CLI + permission-diff guard + GitHub Actions) | Vitest unit/contract + Playwright unpacked extension E2E | Verified on live Gumroad listing `hwrbbv` on 2026-12-17 |
| `mv3-stripe-license-lite` (companion free MIT repo) | $0 (MIT) | 0% (direct Stripe only) | `:fetchStatus` reader only | Lite unit tests | Good way to inspect the client pattern first |
| ExtensionPay | 5% of gross revenue on top of Stripe | 5% ongoing cut | Not included | Not a starter kit | Fast drop-in, but 5% compounds on every sale; verify at extensionpay.com |
| TurboStarter | $149 to $219 one-time | 0% | Not focused on CWS API v2 CLI | Multi-platform SaaS/mobile/extension bundle | Heavy stack if you only need a Chrome extension; verify at turbostarter.dev |
| WXT | $0 (MIT framework) | N/A (no billing) | Framework build/submit tooling; no Stripe server | Framework-level | Strong extension framework, but you still build Stripe licensing yourself; verify at wxt.dev |
| Bare Gumroad MV3 HTML/JS boilerplates | $19+ one-time | N/A (no billing) | Not included | Typically none | Popup/options scaffold only |

## Break-even math vs a 5% wrapper fee

At $39 one-time for the Solo License, a developer breaks even against a 5% third-party transaction wrapper after $780 in gross extension sales ($780 * 5% = $39). Every dollar after $780 stays in your own Stripe account minus Stripe's standard processing fees.
