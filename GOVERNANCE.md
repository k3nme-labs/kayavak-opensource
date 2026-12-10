# How kaya is run

- **Maintainer:** [@k3nme](https://github.com/k3nme), who reviews and merges changes, makes releases and decides when
  there's disagreement. Listed in [.github/CODEOWNERS](.github/CODEOWNERS), so GitHub asks for their review automatically.
- **Bots:** GitHub Actions run the tests and post a checklist on every pull request, so the repetitive checks don't wait
  for a person.
- **Decisions** are made in public issues. A proposal goes ahead if nobody objects within a week (lazy consensus);
  a change that affects every implementation, the specification, the command line or how the project is run starts as an
  RFC in [rfcs/README.md](rfcs/README.md) instead.
- **Becoming a maintainer:** people who review and triage well over time are invited to help with triage, then review.
- **Practice:** this is a practice project for kayavak.com's *Contributing to Open Source* shelf. Good changes are
  merged; practice pull requests that duplicate a merged fix are closed with thanks.
