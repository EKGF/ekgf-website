"""CI must use the repository's canonical package manager declaration."""
import json
import re
import unittest
from pathlib import Path


class PnpmAuthorityTests(unittest.TestCase):
    def test_setup_uses_canonical_package_manager(self):
        root = Path(__file__).resolve().parents[1]
        manifest = json.loads((root / "package.json").read_text())
        self.assertTrue(manifest["packageManager"].startswith("pnpm@"))
        workflow = (root / ".github/workflows/ci.yml").read_text()
        setups = re.findall(r"uses: pnpm/action-setup@[^\n]+\n(.*?)(?=\n      -|$)",
                            workflow, re.S)
        self.assertTrue(setups)
        for setup in setups:
            self.assertNotRegex(setup, r"\bversion:",
                                "packageManager is the single version authority")


if __name__ == "__main__":
    unittest.main()
