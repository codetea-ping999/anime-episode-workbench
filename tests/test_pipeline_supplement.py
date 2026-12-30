import json
import unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
class PipelineSupplementTests(unittest.TestCase):
    def setUp(self):
        self.rows = json.loads((ROOT / "anime-pipeline-supplement.lock.json").read_text())["items"]
        self.ids = {r["id"]: r for r in self.rows}
    def test_exact_scope(self):
        self.assertEqual(len(self.rows), 12)
        self.assertEqual(set(self.ids), {"storyboarder","ip-adapter","comfyui","tooncrafter","framepack","rife","opentoonz","anime-segmentation","anidoc","natron","waifu2x","ltx-video"})
        self.assertEqual(len(json.loads((ROOT / "sources.lock.json").read_text())["items"]), 9)
    def test_pins_and_evidence(self):
        doc = (ROOT / "docs/ANIME_PIPELINE_SUPPLEMENT.md").read_text()
        for r in self.rows:
            self.assertRegex(r["commit"], r"^[0-9a-f]{40}$")
            self.assertIn(r["url"]+"/blob/"+r["commit"]+"/"+r["readme"], doc)
            self.assertIs(r["runtime_tested"], False)
            for m in r["model_cards"]:
                self.assertRegex(m["commit"], r"^[0-9a-f]{40}$")
                self.assertTrue(m["url"].endswith("/tree/"+m["commit"]))
    def test_license_separation(self):
        self.assertEqual(self.ids["storyboarder"]["code_license"], "UNCONFIRMED")
        self.assertIsNone(self.ids["storyboarder"]["license_path"])
        self.assertEqual(self.ids["comfyui"]["code_license"], "GPL-3.0")
        self.assertEqual(self.ids["anidoc"]["model_cards"][2]["license_metadata"], "cc-by-nc-4.0")
        self.assertIsNone(self.ids["tooncrafter"]["model_cards"][0]["license_metadata"])
    def test_documented_requirements(self):
        self.assertIn("24GB", self.ids["tooncrafter"]["runtime_en"])
        self.assertIn("6GB", self.ids["framepack"]["runtime_en"])
        self.assertIn("14GB", self.ids["anidoc"]["runtime_en"])
        self.assertIn("MPS", self.ids["ltx-video"]["runtime_en"])
    def test_readme_links(self):
        for name in ("README.md", "README.ja.md"):
            self.assertIn("docs/ANIME_PIPELINE_SUPPLEMENT.md", (ROOT/name).read_text())
if __name__ == "__main__":
    unittest.main()
