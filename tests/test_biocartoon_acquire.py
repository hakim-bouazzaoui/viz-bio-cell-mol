"""Offline integration tests: fake the OFFICIAL BioCartoon command, not its internal search."""
from __future__ import annotations

import hashlib
import json
import os
import stat
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from vizbio.biocartoon_acquire import acquire_biocartoon_asset
from vizbio.cli import main


FAKE_CLI = r'''#!/usr/bin/env python3
import json
import os
import pathlib
import sys

argv = sys.argv[1:]
if argv[:1] == ["get"]:
    ident = argv[1]
    print(json.dumps({
        "id": ident,
        "title": "Nucleus",
        "source": "bioart",
        "source_name": "NIH BioArt",
        "source_url": "https://example.org/asset",
        "credit": "Example Illustrator — CC-BY-4.0",
        "license": "CC-BY-4.0",
        "author": "Example Illustrator",
        "svg_url": None if os.environ.get("FAKE_NO_SVG") else "https://example.org/test.svg",
        "url": "https://example.org/test.png",
        "category": "Cells",
        "variants": [],
    }))
elif argv[:1] == ["fetch"]:
    dest = pathlib.Path(argv[argv.index("--out") + 1])
    if "--svg" in argv:
        data = (
            b"<svg><script>alert(1)</script></svg>"
            if os.environ.get("FAKE_BAD_SVG")
            else b'<svg xmlns="http://www.w3.org/2000/svg" width="10" height="10"><circle cx="5" cy="5" r="4"/></svg>'
        )
    else:
        data = bytes.fromhex(
            "89504e470d0a1a0a0000000d49484452000000010000000108060000001f15c489"
            "0000000b49444154789c636000020000050001a5f645400000000049454e44ae426082"
        )
    if os.environ.get("FAKE_PNG_CHANGED") and "--png" in argv:
        data += b"changed"
    dest.write_bytes(data)
    print(json.dumps({"path": str(dest), "format": "svg" if "--svg" in argv else "png"}))
else:
    print("unsupported", file=sys.stderr)
    sys.exit(2)
'''


class BioCartoonAcquireTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.executable = self.base / "biocartoon"
        self.executable.write_text(FAKE_CLI, encoding="utf-8")
        self.executable.chmod(self.executable.stat().st_mode | stat.S_IXUSR)
        self.manifest = self.base / ".vizbio" / "manifest.json"
        self.assets = self.base / ".vizbio" / "items"

    def acquire(self, **kwargs):
        return acquire_biocartoon_asset(
            "BA000001",
            out_dir=self.assets,
            manifest_path=self.manifest,
            biocartoon_bin=str(self.executable),
            **kwargs,
        )

    def test_svg_acquisition_retains_png_reference_and_provenance(self):
        record = self.acquire()
        self.assertEqual(record["selected_format"], "svg")
        self.assertEqual(record["svg_fidelity"], "unverified_in_Manimble")
        self.assertEqual(record["credit"], "Example Illustrator — CC-BY-4.0")
        self.assertEqual(record["license"], "CC-BY-4.0")
        self.assertEqual(set(record["files"]), {"svg", "png"})
        for details in record["files"].values():
            local = (self.manifest.parent / details["path"]).resolve()
            self.assertTrue(local.is_file())
            self.assertEqual(hashlib.sha256(local.read_bytes()).hexdigest(), details["sha256"])
        saved = json.loads(self.manifest.read_text())
        self.assertEqual(saved["assets"]["BA000001"]["files"], record["files"])
        self.assertFalse(any("search" in x for x in record["retrieval"]["commands"]))

    def test_png_only_fallback(self):
        with patch.dict(os.environ, {"FAKE_NO_SVG": "1"}):
            record = self.acquire()
        self.assertEqual(record["selected_format"], "png")
        self.assertEqual(set(record["files"]), {"png"})

    def test_unsafe_svg_falls_back_to_png_without_losing_provenance(self):
        with patch.dict(os.environ, {"FAKE_BAD_SVG": "1"}):
            record = self.acquire()
        self.assertEqual(record["selected_format"], "png")
        self.assertIn("SVG", record["svg_failure"])
        self.assertTrue(self.manifest.exists())

    def test_explicit_svg_rejects_bad_svg_without_manifest(self):
        with patch.dict(os.environ, {"FAKE_BAD_SVG": "1"}):
            with self.assertRaisesRegex(ValueError, "SVG"):
                self.acquire(preferred_format="svg")
        self.assertFalse(self.manifest.exists())

    def test_invalid_id_is_rejected_before_execution(self):
        with self.assertRaisesRegex(ValueError, "ID"):
            acquire_biocartoon_asset(
                "../../evil", out_dir=self.assets,
                manifest_path=self.manifest, biocartoon_bin=str(self.executable)
            )
        self.assertFalse(self.manifest.exists())

    def test_upstream_byte_drift_is_blocked_unless_force(self):
        first = self.acquire(preferred_format="png")
        with patch.dict(os.environ, {"FAKE_PNG_CHANGED": "1"}):
            with self.assertRaisesRegex(ValueError, "hash différent"):
                self.acquire(preferred_format="png")
            new = self.acquire(preferred_format="png", force=True)
        self.assertNotEqual(first["files"]["png"]["sha256"], new["files"]["png"]["sha256"])

    def test_cli_entrypoint_with_isolated_project_command(self):
        code = main([
            "assets", "biocartoon-acquire", "BA000001",
            "--biocartoon-bin", str(self.executable),
            "--out-dir", str(self.assets),
            "--manifest", str(self.manifest),
        ])
        self.assertEqual(code, 0)
        self.assertTrue(self.manifest.is_file())


if __name__ == "__main__":
    unittest.main()
