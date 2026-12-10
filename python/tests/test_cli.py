from click.testing import CliRunner

from kaya.cli import main


def test_stats(tmp_path):
    page = tmp_path / "p.md"
    page.write_text("# Hi\n\nfour words are here\n")
    result = CliRunner().invoke(main, ["stats", str(page)])
    assert result.exit_code == 0
    assert "3 lines, 5 words, 1 heading," in result.output


def test_stats_singular_and_zero(tmp_path):
    one = tmp_path / "one.md"
    one.write_text("hello")
    result = CliRunner().invoke(main, ["stats", str(one)])
    assert result.exit_code == 0
    assert "1 line, 1 word, 0 headings," in result.output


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
