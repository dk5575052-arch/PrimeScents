# PrimeScents

An open-source fragrance knowledge explorer for learning about fragrance notes, fragrance families, and perfume composition vocabulary.

> **Project status:** Early development (v0.1.0). The project is educational and community-driven. It is not a perfume formulation, medical, or safety-advice tool.

## What it does

- Browse a small, structured catalogue of fragrance notes.
- Search notes by name, family, or description.
- Filter notes by fragrance family.
- View individual note profiles in the terminal.
- Contribute corrections and new entries through issues and pull requests.

## Quick start

Requires Python 3.10 or newer. No third-party packages are required.

```bash
git clone https://github.com/dk5575052-arch/PrimeScents.git
cd PrimeScents
python -m primescents list
python -m primescents search rose
python -m primescents families
python -m primescents show bergamot
```

On Windows, use `py` instead of `python` if that is how Python is installed.

## Example commands

| Command | Purpose |
| --- | --- |
| `python -m primescents list` | List all notes |
| `python -m primescents search woody` | Search notes |
| `python -m primescents families` | List fragrance families |
| `python -m primescents show bergamot` | Show a note profile |

## Project structure

```text
PrimeScents/
├── primescents/
│   ├── __init__.py
│   ├── __main__.py
│   ├── catalog.py
│   └── data/
│       └── notes.json
├── tests/
│   └── test_catalog.py
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── LICENSE
└── README.md
```

## Data and accuracy

The initial catalogue is intentionally small. Descriptions are concise educational summaries, not claims about every material's chemistry, origin, performance, or safety. Please open an issue with a reliable reference when suggesting factual corrections. We aim to record sources as the dataset grows.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md), search existing issues, and open an issue before making a large change. Small, well-scoped pull requests are welcome.

## Roadmap

- [x] Initial searchable fragrance-note catalogue
- [x] Command-line interface
- [x] Automated tests
- [ ] Add cited references for each catalogue entry
- [ ] Add perfume profiles with clearly sourced data
- [ ] Add export to JSON and CSV
- [ ] Explore a web interface after the data model stabilizes

## License

MIT. See [LICENSE](LICENSE).
