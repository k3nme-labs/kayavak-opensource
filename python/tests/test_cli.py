from click.testing import CliRunner

from kaya.cli import main


def test_stats(tmp_path):
    page = tmp_path / "p.md"
    page.write_text("# Hi\n\nfour words are here\n")
    result = CliRunner().invoke(main, ["stats", str(page)])
    assert result.exit_code == 0
    assert "3 lines, 5 words, 1 heading" in result.output


def test_stats_uses_singular_nouns_for_a_count_of_one(tmp_path):
    page = tmp_path / "t.md"
    page.write_text("# Title\n")
    result = CliRunner().invoke(main, ["stats", str(page)])
    assert result.exit_code == 0
    assert f"{page}: 1 line, 1 word, 1 heading, 0.0 min at 200 words a minute" in result.output


def test_links_fails_on_a_missing_file(tmp_path):
    page = tmp_path / "p.md"
    page.write_text("[x](nope.md)\n")
    result = CliRunner().invoke(main, ["links", str(page)])
    assert result.exit_code == 1
    assert "p.md:1: no such file: nope.md" in result.output


def test_headings_passes_a_good_outline(tmp_path):
    page = tmp_path / "p.md"
    page.write_text("# A\n## B\n")
    result = CliRunner().invoke(main, ["headings", str(page)])
    assert result.exit_code == 0
