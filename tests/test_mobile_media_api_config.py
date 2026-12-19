"""Check the optional API overlay using disposable Compose inputs."""
import json
from pathlib import Path
import subprocess
import tempfile
import unittest


class MobileMediaConfigTests(unittest.TestCase):
    def test_only_api_receives_raw_mobile_credentials(self):
        """Require the private file and preserve literal dollar signs in its values."""
        overlay = Path(__file__).resolve().parents[1] / "mobile-media-api-compose.yml"
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / "base.yml").write_text(
                "services:\n  oldap-api: {image: example}\n"
                "  oldap-jena-identity: {image: example}\n"
            )
            (root / "overlay.yml").write_bytes(overlay.read_bytes())
            command = ["docker", "compose", "-f", "base.yml", "-f", "overlay.yml",
                       "config", "--format", "json"]
            missing = subprocess.run(command, cwd=root, capture_output=True)
            self.assertNotEqual(missing.returncode, 0)
            values = {
                "OLDAP_MOBILE_MEDIA_SERVICE_USER": "mobilemedia",
                "OLDAP_MOBILE_MEDIA_SERVICE_PASSWORD": "example$UNEXPANDED",
                "OLDAP_MOBILE_MEDIA_SERVICE_JWT_SECRET": "fixture$UNEXPANDED",
            }
            (root / "mobile-media-api.env").write_text(
                "".join(f"{key}={value}\n" for key, value in values.items())
            )
            config = json.loads(subprocess.check_output(command, cwd=root))["services"]
            # Compose escapes literal dollars when rendering a reusable config.
            rendered = {key: value.replace("$", "$$") for key, value in values.items()}
            self.assertEqual(config["oldap-api"]["environment"], rendered)
            self.assertFalse(config["oldap-jena-identity"].get("environment"))
