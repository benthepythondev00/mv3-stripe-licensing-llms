"""Offline unit tests for the mv3-stripe-licensing-llms bundle."""
from __future__ import annotations

import json
import pathlib
import subprocess
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import verify  # noqa: E402


class TestBundle(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
        cls.schema = json.loads((ROOT / "schema.json").read_text(encoding="utf-8"))
        cls.llms_txt = (ROOT / "llms.txt").read_text(encoding="utf-8")
        cls.llms_full = (ROOT / "llms-full.txt").read_text(encoding="utf-8")
        cls.readme = (ROOT / "README.md").read_text(encoding="utf-8")

    def test_verify_script_passes_cleanly(self) -> None:
        errors, stats = verify.validate_bundle()
        self.assertEqual(errors, [], f"Validation errors: {errors}")
        self.assertEqual(stats["twins"], 9)
        self.assertEqual(stats["faq"], 12)
        self.assertEqual(stats["comparison"], 6)

    def test_verify_cli_exit_zero(self) -> None:
        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "verify.py"), "--check"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(proc.returncode, 0, proc.stderr or proc.stdout)
        self.assertIn("OK:", proc.stdout)

    def test_pricing_tiers_match_gumroad(self) -> None:
        tiers = {t["id"]: t for t in self.catalog["pricing"]["tiers"]}
        self.assertEqual(tiers["solo"]["price_usd"], 39.0)
        self.assertEqual(tiers["solo"]["price_cents"], 3900)
        self.assertEqual(tiers["solo"]["seats"], 1)
        self.assertEqual(tiers["team"]["price_usd"], 119.0)
        self.assertEqual(tiers["team"]["price_cents"], 11900)
        self.assertEqual(tiers["team"]["seats"], 10)
        self.assertEqual(tiers["oss_lite"]["price_usd"], 0.0)
        self.assertFalse(self.catalog["pricing"]["is_recurring"])

    def test_server_endpoints_documented(self) -> None:
        paths = {(e["method"], e["path"].split("?")[0]) for e in self.catalog["architecture"]["server"]["endpoints"]}
        self.assertIn(("GET", "/health"), paths)
        self.assertIn(("GET", "/licenses/verify"), paths)
        self.assertIn(("POST", "/licenses/verify"), paths)
        self.assertIn(("POST", "/licenses/stripe"), paths)
        server_md = (ROOT / "licensing-server-api.md").read_text(encoding="utf-8")
        for tok in ("/health", "/licenses/verify", "/licenses/stripe", "timingSafeEqual", "LICENSE_PEPPER"):
            self.assertIn(tok, server_md)

    def test_cws_v2_cli_commands_documented(self) -> None:
        self.assertEqual(self.catalog["architecture"]["cws_ci"]["cli_commands"], ["status", "bump", "upload", "publish"])
        cws_md = (ROOT / "cws-v2-ci.md").read_text(encoding="utf-8")
        for tok in ("chromewebstore.googleapis.com/upload/v2", ":publish", "release-cws.yml", "CWS_REFRESH_TOKEN"):
            self.assertIn(tok, cws_md)

    def test_manifest_permissions_match_starter_kit(self) -> None:
        self.assertEqual(
            self.catalog["architecture"]["extension"]["permissions"],
            ["storage", "alarms", "contextMenus"],
        )

    def test_llms_txt_structure_and_links(self) -> None:
        self.assertTrue(self.llms_txt.startswith("# "))
        self.assertIn("## Core Documentation", self.llms_txt)
        self.assertIn("## Machine-Readable Files", self.llms_txt)
        self.assertIn(verify.GUMROAD_URL, self.llms_txt)
        self.assertIn(verify.OSS_LITE_URL, self.llms_txt)

    def test_llms_full_deterministic_sync(self) -> None:
        self.assertEqual(self.llms_full, verify.build_llms_full(self.catalog))
        for twin in self.catalog["docs"]["twins"]:
            self.assertIn(f"<!-- source: {twin['file']} -->", self.llms_full)

    def test_schema_json_ld_truthful(self) -> None:
        graph = self.schema["@graph"]
        types = {n["@type"] for n in graph}
        self.assertEqual(types, {"Product", "SoftwareSourceCode", "FAQPage"})
        product = next(n for n in graph if n["@type"] == "Product")
        self.assertNotIn("aggregateRating", product)
        self.assertNotIn("review", product)
        self.assertEqual(product["sku"], "hwrbbv")

    def test_faq_parity_across_catalog_schema_and_markdown(self) -> None:
        faq_node = next(n for n in self.schema["@graph"] if n["@type"] == "FAQPage")
        self.assertEqual(len(faq_node["mainEntity"]), len(self.catalog["faq"]))
        faq_md = (ROOT / "faq.md").read_text(encoding="utf-8")
        for item in self.catalog["faq"]:
            self.assertIn(f"## {item['question']}", faq_md)
            self.assertIn(item["answer"], faq_md)

    def test_readme_attribution_and_google_note(self) -> None:
        self.assertIn(verify.GUMROAD_URL, self.readme)
        self.assertIn(verify.OSS_LITE_URL, self.readme)
        self.assertIn("Google", self.readme)
        self.assertIn("scripts/verify.py --check", self.readme)

    def test_no_forbidden_hosts_or_dashes(self) -> None:
        for path in ROOT.glob("*.md"):
            text = path.read_text(encoding="utf-8")
            self.assertNotIn("\u2014", text, f"em dash in {path.name}")
            self.assertNotIn("\u2013", text, f"en dash in {path.name}")
            self.assertNotIn("benthepythondev00.github.io", text, f"github.io in {path.name}")
            self.assertNotIn("listingrail.com", text, f"listingrail.com in {path.name}")


if __name__ == "__main__":
    unittest.main()
