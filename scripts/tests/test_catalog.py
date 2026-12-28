"""The words for Sphere's pages (docs/site) match the lenses and frames that ship."""

import os
import runpy
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITE = os.path.join(REPO, "docs", "site")
build = runpy.run_path(os.path.join(SITE, "build-catalog"))


class CatalogTests(unittest.TestCase):
    def test_every_lens_and_frame_says_what_it_is(self) -> None:
        missing = [name for name, meta in build["files"]().items() if not meta["summary"]]
        self.assertEqual([], missing, "give each a summary: line")

    def test_the_catalog_lists_exactly_what_ships(self) -> None:
        words = build["words"]()
        listed = [lens["slug"] for group in words["groups"] for lens in group["lenses"]] + list(words["frames"])
        self.assertEqual(sorted(build["files"]()), sorted(listed), "add or remove it in docs/site/catalog.json")

    def test_the_generated_catalog_is_current(self) -> None:
        with open(os.path.join(SITE, "CATALOG.md"), encoding="utf-8") as handle:
            self.assertEqual(build["render"](), handle.read(), "run docs/site/build-catalog")


if __name__ == "__main__":
    unittest.main()
