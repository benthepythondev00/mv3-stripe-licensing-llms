# Manifest V3 Extension Architecture

> The included `extension/` package is a TypeScript + esbuild Manifest V3 Chrome extension with Popup, Options, ephemeral-safe Service Worker, Content Script, `chrome.alarms` background license refresh, and a 7-day offline grace cache, requesting only three permissions (`storage`, `alarms`, `contextMenus`).

Snapshot date: 2026-12-17.

## Manifest permissions

From `starter-kit/extension/manifest.json`:

- `manifest_version`: `3`
- `permissions`: `["storage", "alarms", "contextMenus"]`
- `host_permissions`: `["http://127.0.0.1/*", "https://api.example.com/*"]` (replace with your deployed licensing API origin before release)
- `background`: ES module service worker (`service-worker.js`, `"type": "module"`)
- `options_ui`: `options.html` (`open_in_tab: true`)
- `content_scripts`: `content.js` running at `document_idle`

## Core surfaces and licensing flow

1. **Install key generation:** On first run, the extension creates a cryptographically random URL-safe install key (16 to 200 characters) stored in `chrome.storage.local`.
2. **Popup UI (Free and Pro states):** Displays current license status, opens direct Stripe Payment Links with `?client_reference_id=<installKey>`, and includes a billing-email restore form for unlocking Pro on additional devices.
3. **Options page:** Persists user preferences in `chrome.storage.sync`.
4. **Ephemeral-safe background service worker:** Uses `chrome.alarms` (never in-memory timers that vanish when MV3 suspends the worker) to refresh license status, sync the toolbar action badge, and register context menus.
5. **7-day offline grace cache:** Verified Pro responses are cached in `chrome.storage.local` with a timestamp so paid users remain unlocked for up to 7 days when offline, on flights, or behind restrictive networks.
6. **Build output:** `npm run build:extension` compiles TypeScript with `esbuild` into `extension/dist`, ready to load unpacked in `chrome://extensions` or package via `npm run zip:extension`.
