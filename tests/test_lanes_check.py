import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("lanes_check", ROOT / "templates" / "repo" / "tools" / "lanes_check.py")
lc = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(lc)

MAP = """
*            claude
/art/        codex
*.wav        codex
/net/        antigravity
/.github/    shared
/release.sh  owner   # trailing comment
/STATE.md    open
"""
RULES = lc.parse_lanes(MAP)


def run(files, body="", branch="x/y", others=None):
    return lc.check(RULES, files, body, branch, others)


def test_last_match_wins_and_patterns():
    assert lc.lane_of("src/a.gd", RULES) == "claude"
    assert lc.lane_of("art/hero.png", RULES) == "codex"
    assert lc.lane_of("src/sfx/hit.wav", RULES) == "codex"
    assert lc.lane_of("net/room.gd", RULES) == "antigravity"
    assert lc.lane_of(".github/workflows/ci.yml", RULES) == "shared"
    assert lc.lane_of("release.sh", RULES) == "owner"
    assert lc.lane_of("STATE.md", RULES) == "open"


def test_agent_lanes_come_from_the_map():
    assert lc.agent_lanes(RULES) == ["claude", "codex", "antigravity"]


def test_lane_inferred_when_files_stay_in_one_lane():
    ok, lines = run(["art/a.png", "STATE.md"])
    assert ok and "codex" in lines[0]


def test_branch_prefix_and_alias():
    assert lc.pr_lane("", "ag/lobby", ["antigravity"]) == "antigravity"
    assert lc.pr_lane("", "codex/sfx", ["codex"]) == "codex"
    assert lc.pr_lane("", "fix/x", ["codex"]) == ""


def test_cross_lane_without_note_fails():
    ok, lines = run(["src/a.gd", ".github/workflows/ci.yml"], "Lane: claude")
    assert not ok
    assert any("without a note" in l and "ci.yml" in l for l in lines)


def test_cross_lane_with_note_passes():
    ok, _ = run(["src/a.gd", "art/a.png"], "Lane: claude\nCross-lane: Codex agreed in TASKS.md")
    assert ok


def test_template_placeholders_do_not_count():
    ok, lines = run(["src/a.gd", "art/a.png"], "Lane: <claude, codex or antigravity>\nCross-lane: none")
    assert not ok and "No lane" in lines[0]


def test_unknown_lane_fails():
    ok, lines = run(["src/a.gd"], "Lane: bob")
    assert not ok and "Unknown lane" in lines[0]


def test_open_files_need_nothing():
    ok, _ = run(["STATE.md"])
    assert ok


def test_overlap_with_other_open_pr_warns_but_passes():
    ok, lines = run([".github/x.yml"], "Cross-lane: CI tweak", others={"7": [".github/x.yml"], "8": ["src/b.gd"]})
    assert ok
    warn = [l for l in lines if l.startswith("- ⚠️")]
    assert len(warn) == 1 and "#7" in warn[0] and "shared hotspot" in warn[0]


def test_bad_map_line_is_rejected():
    try:
        lc.parse_lanes("/a/ b c")
    except ValueError:
        return
    raise AssertionError("expected ValueError")


def test_main_exit_codes(tmp_path):
    (tmp_path / "lanes").write_text(MAP)
    (tmp_path / "files").write_text("src/a.gd\nart/a.png\n")
    (tmp_path / "body").write_text("Lane: claude\n")
    args = ["--lanes", str(tmp_path / "lanes"), "--files", str(tmp_path / "files"), "--body", str(tmp_path / "body")]
    assert lc.main(args) == 1
    (tmp_path / "body").write_text("Lane: claude\nCross-lane: hook for Codex\n")
    assert lc.main(args + ["--summary", str(tmp_path / "sum.md")]) == 0
    assert "### Lanes" in (tmp_path / "sum.md").read_text()
