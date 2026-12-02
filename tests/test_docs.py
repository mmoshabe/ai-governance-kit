"""The training pack stays consistent: every citation resolves, every module lists its references, generated
annexures match their YAML sources, and every test a control relies on exists."""

import importlib.util
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("build_docs", ROOT / "scripts" / "build_docs.py")
bd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bd)
REFS = bd.load_refs()


def test_every_cited_reference_exists_and_has_a_source():
    for p in bd.module_files():
        for k in bd.KEY.findall(p.read_text()):
            assert k in REFS, f"{p.name} cites unknown {k}"
    for k, r in REFS.items():
        assert r["url"].startswith("https://") and r["confidence"] in ("high", "medium"), k


def test_every_module_ends_with_its_own_references():
    for p in sorted(bd.DOCS.glob("[0-9][0-9]-*.md")):
        text = p.read_text()
        used = set(bd.KEY.findall(bd.strip_generated(text)))
        if used:
            assert bd.START in text, f"{p.name}: run scripts/build_docs.py"
            listed = set(re.findall(r"^\| (R-[\w.\-]+) \|", text.split(bd.START)[1], re.M))
            assert listed == used, f"{p.name}: References section is out of date; run scripts/build_docs.py"


def test_generated_annexures_match_their_sources():
    assert (bd.DOCS / "annex-c-control-matrix.md").read_text() == bd.annex_c(REFS), "run scripts/build_docs.py"


def test_controls_point_at_real_tests_and_real_references():
    controls = yaml.safe_load((ROOT / "controls.yaml").read_text())["controls"]
    assert len({c["id"] for c in controls}) == len(controls)
    for c in controls:
        for k in c["refs"]:
            assert k in REFS, f"{c['id']} cites unknown {k}"
        for t in c.get("tests") or []:
            path, name = t.split("::")
            assert re.search(rf"^def {re.escape(name)}\(", (ROOT / path).read_text(), re.M), f"{c['id']}: missing test {t}"


def test_templates_exist():
    for name in ("AGENTS.md", "PIIA-template.md", "post-incident-report.md"):
        assert (ROOT / "templates" / name).read_text().strip()
