"""Regression tests for the standalone documentation build."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from build import build, HERE


class DocsBuild(unittest.TestCase):
    def test_build_and_edit(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "history.md"
            original = (HERE / "history.md").read_text(encoding="utf-8")
            source.write_text(original, encoding="utf-8")
            out = root / "out"
            build(source, out)
            before = {p.name: p.read_bytes() for p in out.iterdir()}
            build(source, out)
            self.assertEqual(before, {p.name: p.read_bytes() for p in out.iterdir()})
            self.assertEqual(set(before), {"history.generated.tsx", "ko.html", "en.html", "ja.html", "source.sha256"})
            source.write_text(original.replace("모바일 개발에서 CLI로", "변경 확인 <script>test</script>"), encoding="utf-8")
            build(source, out)
            self.assertNotEqual(before["history.generated.tsx"], (out / "history.generated.tsx").read_bytes())
            self.assertIn("&lt;script&gt;test&lt;/script&gt;", (out / "ko.html").read_text())
            self.assertNotIn("<script>", (out / "ko.html").read_text())
            for lang in ("en", "ja"):
                self.assertEqual(before[f"{lang}.html"], (out / f"{lang}.html").read_bytes())
            snapshot = {p.name: p.read_bytes() for p in out.iterdir()}
            source.write_text(original.replace("## ja", "## xx"), encoding="utf-8")
            with self.assertRaises(ValueError):
                build(source, out)
            self.assertEqual(snapshot, {p.name: p.read_bytes() for p in out.iterdir()})


if __name__ == "__main__":
    unittest.main(verbosity=2)
