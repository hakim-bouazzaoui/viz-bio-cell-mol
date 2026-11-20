"""Offline molecular adapter tests; no Blender or PyMOL is required in CI."""
from __future__ import annotations

import json
import os
import stat
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from vizbio.cli import main
from vizbio.molecular import doctor, render_structure

FAKE_RENDERER = r'''#!/usr/bin/env python3
import json
import os
import pathlib
import sys

args = sys.argv[1:]
if args == ["doctor"]:
    print("upstream doctor OK")
    sys.exit(0)
if args[0] != "render":
    sys.exit(2)
if os.getenv("MOCK_FAILURE"):
    print("upstream failure", file=sys.stderr)
    sys.exit(6)
target = pathlib.Path(args[args.index("-o") + 1])
target.write_bytes(bytes.fromhex("89504e470d0a1a0a") + b"test-data")
if not os.getenv("MOCK_NO_MANIFEST"):
    upstream = target.with_suffix(".render")
    upstream.mkdir()
    (upstream / "manifest.json").write_text(json.dumps({"upstream": True}))
print("render OK")
'''


class MolecularAdapterTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.folder = Path(self.temp.name)
        self.exe = self.folder / "fake-mol-blender"
        self.exe.write_text(FAKE_RENDERER, encoding="utf-8")
        self.exe.chmod(self.exe.stat().st_mode | stat.S_IXUSR)
        self.source = self.folder / "public.cif"
        self.source.write_text("data_public_example", encoding="utf-8")
        self.output = self.folder / "protein.png"

    def test_doctor_calls_upstream(self):
        result = doctor(executable=str(self.exe))
        self.assertEqual(result["doctor"], "passed")

    def test_render_cif_verifies_upstream_outputs_and_provenance(self):
        result = render_structure(
            self.source, self.output, executable=str(self.exe),
            preset="mint_sky_assembly", rough=True, save_blend=True
        )
        self.assertTrue(self.output.is_file())
        self.assertTrue(Path(result["upstream_manifest"]).is_file())
        self.assertEqual(result["scientific_review"], "required")
        self.assertEqual(len(result["source_sha256"]), 64)

    def test_no_overwrite_existing_output(self):
        render_structure(self.source, self.output, executable=str(self.exe))
        with self.assertRaises(FileExistsError):
            render_structure(self.source, self.output, executable=str(self.exe))

    def test_untrusted_pse_rejected_before_launch(self):
        source = self.folder / "untrusted.pse"
        source.write_bytes(b"pse")
        with self.assertRaisesRegex(ValueError, "PyMOL"):
            render_structure(source, self.output, executable=str(self.exe))
        self.assertFalse(self.output.exists())

    def test_explicitly_trusted_pse_supported(self):
        source = self.folder / "self-created.pse"
        source.write_bytes(b"pse")
        result = render_structure(
            source, self.output, executable=str(self.exe), trusted_pse=True
        )
        self.assertTrue(Path(result["upstream_manifest"]).exists())

    def test_style_and_preset_are_exclusive(self):
        style = self.folder / "style.json"
        style.write_text("{}")
        with self.assertRaisesRegex(ValueError, "soit"):
            render_structure(self.source, self.output, executable=str(self.exe),
                             style_json=style, preset="mint_sky_assembly")

    def test_missing_renderer_returns_error_not_synthetic_success(self):
        with self.assertRaisesRegex(RuntimeError, "absent"):
            render_structure(self.source, self.output,
                             executable=str(self.folder / "does-not-exist"))
        self.assertFalse(self.output.exists())

    def test_failed_upstream_does_not_report_success(self):
        with patch.dict(os.environ, {"MOCK_FAILURE": "1"}):
            with self.assertRaisesRegex(RuntimeError, "code 6"):
                render_structure(self.source, self.output, executable=str(self.exe))

    def test_missing_manifest_rejects_fake_success(self):
        with patch.dict(os.environ, {"MOCK_NO_MANIFEST": "1"}):
            with self.assertRaisesRegex(RuntimeError, "Manifeste"):
                render_structure(self.source, self.output, executable=str(self.exe))

    def test_animation_flags_and_cli_entrypoint(self):
        status = main([
            "molecules", "render", str(self.source), "-o", str(self.output),
            "--animation", "rock", "--duration", "2", "--fps", "12",
            "--rock-angle", "10", "--gif", "--mol-blender-bin", str(self.exe)
        ])
        self.assertEqual(status, 0)
        self.assertTrue(self.output.is_file())

    def test_invalid_animation_combination(self):
        with self.assertRaisesRegex(ValueError, "exigent"):
            render_structure(self.source, self.output, executable=str(self.exe), gif=True)

    def test_no_creating_output_directory_implicitly(self):
        with self.assertRaisesRegex(ValueError, "répertoire"):
            render_structure(
                self.source, self.folder / "absent" / "image.png",
                executable=str(self.exe)
            )


if __name__ == "__main__":
    unittest.main()
