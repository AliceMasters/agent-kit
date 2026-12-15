import importlib.util
from pathlib import Path

SPEC = importlib.util.spec_from_file_location(
    "check_codemap", Path(__file__).resolve().parents[1] / "scripts" / "check_codemap.py")
cc = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(cc)


def make_repo(tmp_path, codemap=None, entries=("src/", "godot/", "build.bat")):
    for e in entries:
        p = tmp_path / e.rstrip("/")
        p.mkdir() if e.endswith("/") else p.write_text("x")
    if codemap is not None:
        (tmp_path / "CODEMAP.md").write_text(codemap)
    return tmp_path


def test_missing_codemap_fails(tmp_path):
    assert cc.main([str(make_repo(tmp_path))]) == 1


def test_all_entries_mentioned_passes(tmp_path):
    repo = make_repo(tmp_path, "| `src/` | a |\n| `godot/` | b |\n| `build.bat` | c |\n")
    assert cc.main([str(repo)]) == 0


def test_unmentioned_entry_fails(tmp_path, capsys):
    repo = make_repo(tmp_path, "| `src/` | a |\n| `build.bat` | c |\n")
    assert cc.main([str(repo)]) == 1
    assert "godot/" in capsys.readouterr().out


def test_too_long_fails(tmp_path):
    body = "| `src/` |\n| `godot/` |\n| `build.bat` |\n" + "x\n" * 200
    assert cc.main([str(make_repo(tmp_path, body))]) == 1


def test_ignore_flag(tmp_path):
    repo = make_repo(tmp_path, "| `src/` | a |\n| `build.bat` | c |\n")
    assert cc.main([str(repo), "--ignore", "godot"]) == 0


def test_template_lists_required_sections():
    tpl = (Path(__file__).resolve().parents[1] / "templates" / "repo" / "CODEMAP.md").read_text()
    for section in ("## Top level", "## Core systems", "## Fragile spots", "## Commands"):
        assert section in tpl
