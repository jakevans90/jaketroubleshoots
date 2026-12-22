"""Guard the Jekyll exclusion and the resulting Pages artifact inventory."""

import io
from pathlib import Path
import sys
import tarfile
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from check_pages_artifact import inspect_artifact


class PagesArtifactTests(unittest.TestCase):
    def test_jekyll_excludes_editorial_sources_without_losing_defaults(self):
        config = (ROOT / "_config.yml").read_text(encoding="utf-8")
        entries = {
            line.strip()[2:].strip()
            for line in config.splitlines()
            if line.startswith("  - ")
        }
        self.assertIn("exclude:", config.splitlines())
        self.assertTrue({"incoming-guides", "reports"} <= entries)
        self.assertTrue({
            "Gemfile", "Gemfile.lock", "node_modules", "vendor/bundle/",
            "vendor/cache/", "vendor/gems/", "vendor/ruby/",
        } <= entries)

    def make_archive(self, names):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        archive = Path(temporary.name) / "artifact.tar"
        with tarfile.open(archive, "w") as output:
            for name in names:
                content = b"fixture"
                member = tarfile.TarInfo(name)
                member.size = len(content)
                output.addfile(member, io.BytesIO(content))
        return archive

    def test_clean_built_artifact(self):
        archive = self.make_archive(["./index.html", "./guides/example.html", "./style.css"])
        self.assertEqual(inspect_artifact(archive), (3, []))

    def test_built_artifact_detects_both_editorial_directories(self):
        archive = self.make_archive([
            "./incoming-guides/batch/draft.html",
            "./reports/review.html",
            "./guides/published.html",
        ])
        self.assertEqual(inspect_artifact(archive), (3, [
            "incoming-guides/batch/draft.html", "reports/review.html",
        ]))


if __name__ == "__main__":
    unittest.main()
