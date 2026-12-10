"""The ``kaya`` command."""

from __future__ import annotations

from pathlib import Path

import click

from . import headings as headings_mod
from . import links as links_mod
from .text import DEFAULT_WPM, count

FILES = click.argument("files", nargs=-1, required=True, type=click.Path(exists=True, dir_okay=False, path_type=Path))


@click.group()
def main() -> None:
    """Small checks for Markdown files."""


def _plural(count: int, one: str, many: str) -> str:
    """The noun that agrees with ``count``."""
    return one if count == 1 else many


@main.command()
@FILES
def stats(files: tuple[Path, ...]) -> None:
    """Lines, words, headings and reading time for each file."""
    for path in files:
        s = count(path.read_text(encoding="utf-8"))
        click.echo(
            f"{path}: {s.lines} {_plural(s.lines, 'line', 'lines')}, "
            f"{s.words} {_plural(s.words, 'word', 'words')}, "
            f"{s.headings} {_plural(s.headings, 'heading', 'headings')}, "
            f"{s.minutes():.1f} min at {DEFAULT_WPM} words a minute"
        )


@main.command()
@FILES
def links(files: tuple[Path, ...]) -> None:
    """Report links to local files that don't exist."""
    problems = 0
    for path in files:
        for link in links_mod.broken(path):
            problems += 1
            click.echo(f"{path}:{link.line}: no such file: {link.target}")
    if problems:
        raise SystemExit(1)
    click.echo("All local links found.")


@main.command()
@FILES
def headings(files: tuple[Path, ...]) -> None:
    """Report headings that skip a level (a ### straight after a #)."""
    problems = 0
    for path in files:
        for h in headings_mod.skips(path.read_text(encoding="utf-8")):
            problems += 1
            click.echo(f"{path}:{h.line}: heading level {h.level} after a shallower one skips a level: {h.title}")
    if problems:
        raise SystemExit(1)
    click.echo("Headings form an outline.")
