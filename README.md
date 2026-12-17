# MV3 + Direct Stripe Licensing + CWS API v2 Starter Kit: Machine-Readable Docs (`llms.txt` & Markdown Twins)

Machine-readable documentation, structured JSON catalog, Schema.org JSON-LD graph, and 9 Markdown twins for the **Chrome Extension MV3 + Direct Stripe Licensing + CWS API v2 Starter Kit** ($39 Solo / $119 Team one-time on Gumroad) and its companion free MIT helper (`benthepythondev00/mv3-stripe-license-lite`).

- **Live commercial checkout (Gumroad):** [https://benthepythondev.gumroad.com/l/hwrbbv](https://benthepythondev.gumroad.com/l/hwrbbv)
- **Free MIT GitHub companion:** [https://github.com/benthepythondev00/mv3-stripe-license-lite](https://github.com/benthepythondev00/mv3-stripe-license-lite)
- **Root agent index:** [llms.txt](https://raw.githubusercontent.com/benthepythondev00/mv3-stripe-licensing-llms/main/llms.txt)
- **Single-file full reference:** [llms-full.txt](https://raw.githubusercontent.com/benthepythondev00/mv3-stripe-licensing-llms/main/llms-full.txt)

## Why this repository exists

Gumroad product pages render dynamic HTML and do not serve `/llms.txt` or `.md` twins. AI coding assistants and research agents can fetch the raw Markdown and JSON files here cleanly without brittle HTML scraping. Note that Google's search guidance states `llms.txt` is not required for Google Search visibility; the practical value of this repository is clean, deterministic Markdown and JSON for AI agents and developers evaluating the starter kit.

## File inventory

| File | Description |
| --- | --- |
| `llms.txt` | Root index following the llmstxt.org layout |
| `llms-full.txt` | Deterministic concatenation of all 9 Markdown twins |
| `catalog.json` | Structured product, pricing, API contract, CWS CLI, comparison, and FAQ data |
| `schema.json` | Schema.org JSON-LD (`Product`, `SoftwareSourceCode`, `FAQPage`) with no invented ratings |
| `overview.md` | Four-pillar overview and verified live surfaces |
| `pricing-and-licenses.md` | Solo ($39) vs Team ($119) vs MIT Lite ($0) pricing and license terms |
| `extension-architecture.md` | MV3 extension surfaces, 7-day offline grace cache, and manifest permissions |
| `licensing-server-api.md` | Zero-dependency Node 22+ HTTP API (`/health`, `/licenses/verify`, `/licenses/stripe`) |
| `cws-v2-ci.md` | Chrome Web Store API v2 CLI (`status`, `bump`, `upload`, `publish`) and `release-cws.yml` |
| `oss-lite-vs-full.md` | Free MIT `mv3-stripe-license-lite` vs full commercial starter kit matrix |
| `comparison.md` | Factual comparison with ExtensionPay, TurboStarter, WXT, and bare MV3 templates |
| `quickstart.md` | Local 5-minute setup, `setup-stripe.mjs`, Docker server deploy, and CWS CI setup |
| `faq.md` | Twelve direct Q&A entries synchronized with `catalog.json` and `schema.json` |

## Verify locally (Python 3.11+, stdlib only)

```bash
python3 scripts/verify.py --check
python3 -m unittest discover -s tests -v
```

To regenerate `llms-full.txt` after editing any twin:

```bash
python3 scripts/verify.py --write-full
```

## Snapshot and scope note

All prices, permissions, endpoints, and competitor citations are a snapshot dated **2026-12-17**. The live Gumroad listing ([https://benthepythondev.gumroad.com/l/hwrbbv](https://benthepythondev.gumroad.com/l/hwrbbv)) is the source of truth for current pricing and availability.

## License

Documentation and verification scripts in this repository are licensed under the [MIT License](LICENSE). The commercial starter kit code distributed on Gumroad is governed by its Solo or Team commercial license.
