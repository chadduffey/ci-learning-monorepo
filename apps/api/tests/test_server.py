from __future__ import annotations

import os
import sys
import unittest
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from api_service.server import build_health_payload, build_message_payload


class ApiPayloadTests(unittest.TestCase):
    def test_health_payload_has_service_identity(self) -> None:
        payload = build_health_payload()

        self.assertEqual(payload["status"], "ok")
        self.assertEqual(payload["service"], "api")
        self.assertIn("version", payload)

    def test_message_payload_uses_default_message(self) -> None:
        os.environ.pop("API_MESSAGE", None)

        payload = build_message_payload()

        self.assertEqual(payload["message"], "hello from the api")

    def test_message_payload_can_be_overridden(self) -> None:
        os.environ["API_MESSAGE"] = "from test"
        self.addCleanup(os.environ.pop, "API_MESSAGE", None)

        payload = build_message_payload()

        self.assertEqual(payload["message"], "from test")


if __name__ == "__main__":
    unittest.main()
