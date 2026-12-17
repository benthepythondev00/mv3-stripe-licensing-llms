# Chrome Web Store API v2 CLI and GitHub Actions CI

> After Google deprecated Chrome Web Store API v1 in October 2026, legacy upload scripts broke. This starter kit includes a TypeScript CLI and GitHub Actions workflow built directly on Chrome Web Store API v2 (`chromewebstore.googleapis.com/upload/v2` and `/v2/:publish`) with OAuth2 refresh-token auth, async upload polling, and a manifest permission-diff guard.

Snapshot date: 2026-12-17.

## CLI commands

Entrypoint: `starter-kit/cws/src/cli.ts` (run with Node 22+ `--experimental-strip-types`).

| Command | Script | What it does |
| --- | --- | --- |
| `status` | `npm run cws:status` | Exchanges OAuth2 refresh token and calls `:fetchStatus` to print published and pending item versions |
| `bump [manifestPath]` | `node --experimental-strip-types cws/src/cli.ts bump` | Increments the patch version in `extension/manifest.json` |
| `upload <zipPath>` | `node --experimental-strip-types cws/src/cli.ts upload <zip>` | Uploads a built extension zip via `chromewebstore.googleapis.com/upload/v2` and polls async upload status until complete |
| `publish <zipPath>` | `npm run cws:publish -- <zip>` | Uploads via API v2, polls until ready, and calls `:publish` (`DEFAULT_PUBLISH`) to submit for review |

## Required environment variables (GitHub Actions secrets)

- `CWS_CLIENT_ID`: Google Cloud Desktop OAuth client ID
- `CWS_CLIENT_SECRET`: Google Cloud Desktop OAuth client secret
- `CWS_REFRESH_TOKEN`: OAuth2 refresh token authorized with scope `https://www.googleapis.com/auth/chromewebstore`
- `CWS_PUBLISHER_ID`: Chrome Web Store publisher ID
- `CWS_ITEM_ID`: Chrome Web Store extension item ID

## Permission-diff guard and release workflow

- **Permission-diff guard:** Compares manifest permissions against the expected baseline before submission so unintended new permissions do not trigger surprise Chrome Web Store manual review delays.
- **GitHub Actions (`cws/.github/workflows/release-cws.yml`):** Tag-triggered workflow (for example pushing `v1.0.1`) that runs TypeScript typecheck, Vitest tests, extension zip packaging, API v2 upload, and store submission automatically.
