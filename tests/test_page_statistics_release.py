"""Validate the optional overlay offline against a minimal installed Jena layout."""

import json
from pathlib import Path
import runpy
import shutil
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
routine = runpy.run_path(str(ROOT / "scripts/update-jena-applications.py"))


class StatisticsRelease(unittest.TestCase):
    def test_separate_sites_and_scoped_rollback(self):
        for host, origins in (
            ("home", ["https://fasnacht.home.org"]),
            ("production", ["https://fasnacht.digital", "https://fasnacht.oldap.org"]),
        ):
            with self.subTest(host=host):
                config = json.loads((ROOT / f"config/page-statistics/{host}.json").read_text())
                self.assertEqual(config["database"], "/var/lib/oldap/statistics/views.sqlite3")
                self.assertEqual(config["timezone"], "Europe/Zurich")
                if host == "production":
                    self.assertEqual(config["country_database"], "/etc/oldap/statistics/Country.mmdb")
                    self.assertEqual(config["trusted_proxies"], ["172.18.0.7/32"])
                else:
                    self.assertNotIn("country_database", config)
                    self.assertNotIn("trusted_proxies", config)
                site = config["sites"]["fasnacht"]
                self.assertEqual(site["origins"], origins)
                self.assertEqual(site["project"], "https://fasnacht.digital")
                pins = ROOT / f"releases/{host}-statistics-20261215-rollback.json"
                images = routine["release_images"](json.loads(pins.read_text()))
                self.assertEqual(set(images), {"api", "fasnacht"})

    @unittest.skipUnless(shutil.which("docker"), "Docker Compose required")
    def test_only_application_settings_change(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            (root / ".env").touch()
            base = root / "docker-compose.yml"
            base.write_text("""
services:
  oldap-jena: {image: example/jena}
  oldap-jena-identity: {image: example/api}
  oldap-api:
    image: example/api
    network_mode: service:oldap-jena
    environment: {OLDAP_BACKEND: jena}
    volumes: [./api:/data]
  fasnachts-page:
    image: example/web
    environment: {PUBLIC_API_URL: "https://api.example.org"}
""")
            overlay = ROOT / "page-statistics-compose.yml"
            configs = routine["configs"](root, {"base": [base], "new": [base, overlay]})
            new = configs["new"]
            api = new["oldap-api"]
            self.assertEqual(api["environment"].pop("OLDAP_STATISTICS_CONFIG"),
                             "/etc/oldap/statistics/sites.json")
            self.assertEqual(new["fasnachts-page"]["environment"].pop("PUBLIC_STATISTICS_SITE"),
                             "fasnacht")
            for target, source, readonly in (
                ("/etc/oldap/statistics", str(root / "page-statistics"), True),
                ("/var/lib/oldap/statistics", "/srv/storage/oldap-data/page-statistics", False),
            ):
                mount = next(v for v in api["volumes"] if v["target"] == target)
                self.assertEqual(mount["source"], source)
                self.assertEqual(mount.get("read_only", False), readonly)
                self.assertFalse(mount.get("bind", {}).get("create_host_path", False))
                api["volumes"].remove(mount)
            self.assertEqual(new, configs["base"])
