# The words for Sphere's pages

The pages about Sphere are built on [rutvijshah.com](https://rutvijshah.com/content/sphere). This folder holds their words, so they change with what they describe.

| File | Holds |
|---|---|
| `catalog.json` | The Catalog page's own text, how lenses are grouped, and the [Lucide](https://lucide.dev) icon of each lens and frame |
| [`CATALOG.md`](CATALOG.md) | Every lens and frame, one line each. Generated; don't edit |
| `build-catalog` | Writes `CATALOG.md` |

Each lens and frame says what it is in its own `summary:` line, written for someone who has never used a sphere.

**Adding or renaming a lens or frame:** give it a `summary:`, add it to `catalog.json`, and run `docs/site/build-catalog`. `scripts/tests/test_catalog.py` fails until all three agree.
