# Contributing to PrimeScents

Thank you for considering a contribution. PrimeScents is an educational project and welcomes careful, respectful improvements.

## Before you start

1. Search existing issues to avoid duplicate work.
2. For a substantial change, open an issue describing the problem and proposed solution.
3. Keep pull requests focused on one improvement.
4. Never submit confidential, copyrighted, or copied database content without permission.

## Adding or correcting a fragrance note

Catalogue entries live in `primescents/data/notes.json`. Each entry should include:

- `id`: stable, lowercase identifier using letters and hyphens.
- `name`: common display name.
- `family`: broad fragrance family.
- `description`: concise, neutral educational description.
- `character`: short descriptive tags.

When making factual claims, include reliable references in the pull request description. Distinguish a single material from an accord (for example, an amber accord).

## Run the tests

Python 3.10 or newer is recommended. From the repository root:

```bash
python -m unittest discover -s tests -v
```

Try the CLI:

```bash
python -m primescents list
python -m primescents search floral
python -m primescents show rose
```

## Pull request checklist

- [ ] The change has a clear purpose.
- [ ] Tests pass locally.
- [ ] Documentation is updated if needed.
- [ ] Catalogue facts include sources where appropriate.
- [ ] No unrelated formatting or generated files are included.

Please be constructive in reviews and explain the reasoning behind requested changes.
