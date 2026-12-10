# Using kaya

kaya reads Markdown files and reports three things. Each command takes one or more files and exits with status 1 if it
finds a problem, so you can use it in scripts and continuous integration.

## Counting: `kaya stats`

```text
$ kaya stats chapter.md
chapter.md: 120 lines, 2410 words, 14 headings, 12.1 min at 200 words a minute
```

Reading time assumes 200 words a minute, a common estimate for adults reading non-fiction silently.

## Links: `kaya links`

Reports links to local files that don't exist. Links to websites and to headings in the same file are not checked, so
the command needs no network and you receive an answer at once.

```text
$ kaya links docs/*.md
docs/usage.md:12: no such file: install.md
```

## Headings: `kaya headings`

Reports headings that skip a level on the way down, such as a `###` straight after a `#`, which breaks the outline
screen readers and tables of contents rely on.

```text
$ kaya headings chapter.md
chapter.md:40: heading level 3 after a shallower one skips a level: Details
```
