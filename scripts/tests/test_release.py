"""Tests for scripts/release: every build comes out as a zip that opens into a working sphere."""

import os
import re
import shutil
import subprocess
import tempfile
import unittest

from sphere_testing import REPO, SCRIPTS, run

RELEASE = os.path.join(SCRIPTS, "release")
BUILDS = sorted(name for name in os.listdir(os.path.join(REPO, "builds")) if name != "README.md")
DOWNLOAD = re.compile(r"releases/latest/download/([\w.-]+\.zip)")


class ReleaseTest(unittest.TestCase):
    base: str = ""  # set in setUp, the unittest way

    def setUp(self):
        self.base = tempfile.mkdtemp(prefix="sphere-release-test-")

    def tearDown(self):
        shutil.rmtree(self.base, ignore_errors=True)

    @unittest.skipIf(shutil.which("unzip") is None, "needs unzip")
    def test_each_download_opens_into_a_sphere_that_starts(self):
        out = os.path.join(self.base, "dist")
        made = run([RELEASE, "--out", out], cwd=self.base)
        self.assertEqual(made.code, 0, made.text)
        self.assertEqual(sorted(os.listdir(out)), [f"sphere-{build}.zip" for build in BUILDS])
        for build in BUILDS:
            with self.subTest(build):
                there = os.path.join(self.base, build)
                subprocess.run(["unzip", "-q", os.path.join(out, f"sphere-{build}.zip"), "-d", there], check=True)
                self.assertEqual(os.listdir(there), ["sphere"])
                sphere = os.path.join(there, "sphere")
                for path in ["AGENTS.md", ".claude/settings.json", ".codex/hooks.json", "core/init.md"]:
                    self.assertTrue(os.path.isfile(os.path.join(sphere, path)), path)
                started = run([os.path.join(sphere, "scripts", "sphere"), "init"], cwd=sphere)
                self.assertEqual(started.code, 0, started.text)
                with open(os.path.join(sphere, "core", "identity.json"), encoding="utf-8") as handle:
                    self.assertIn(f'"{build} ', handle.read())

    def test_the_readme_links_a_download_for_every_build(self):
        with open(os.path.join(REPO, "README.md"), encoding="utf-8") as handle:
            links = set(DOWNLOAD.findall(handle.read()))
        self.assertEqual(sorted(links), [f"sphere-{build}.zip" for build in BUILDS])

    def test_it_wont_publish_without_a_proper_tag_or_notes(self):
        for tag, why in [("1.0", "isn't a release tag"), ("v99.0.0", "write the notes first")]:
            result = run([RELEASE, "--publish", tag], cwd=self.base)
            self.assertEqual(result.code, 1)
            self.assertIn(why, result.err)


if __name__ == "__main__":
    unittest.main()
