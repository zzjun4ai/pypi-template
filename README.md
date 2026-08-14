# PyPI Package Template

A small, modern template for building, testing, and publishing a typed Python package. It uses `pyproject.toml`, the `src/` layout, pytest, Ruff, and PyPI Trusted Publishing.

## Use this template

After creating a repository from this template, replace these values before the first release:

1. Distribution name: `zzjun-pypi-template` in `pyproject.toml` and workflow URLs.
2. Import package: rename `src/pypi_template/` and update imports and setuptools package-data settings.
3. CLI command: replace `pypi-template` under `[project.scripts]`.
4. Description, author, repository URLs, license, classifiers, and dependencies.
5. Example implementation and tests.

The distribution name may contain hyphens, but the Python import package should use underscores. The distribution name must also be unique on PyPI.

## Local development

Create and activate a virtual environment, then install the editable package:

```bash
python -m venv .venv
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

Run all checks:

```bash
python -m ruff check .
python -m pytest --cov --cov-report=term-missing
python -m build
python -m twine check --strict dist/*
```

Try the example package:

```bash
pypi-template Codex
python -m pypi_template PyPI
```

## Release

The repository contains two tokenless publishing workflows:

- `Publish to TestPyPI`: manually started from GitHub Actions.
- `Publish to PyPI`: started when a GitHub Release is published.

Before using them, configure Trusted Publishers on TestPyPI and PyPI. Use the GitHub owner/repository and the exact workflow filename shown in [docs/releasing.md](docs/releasing.md).

Every release needs a new version in `pyproject.toml`; PyPI does not allow replacing an already published file/version.

## Project layout

```text
.
├── pyproject.toml
├── src/pypi_template/
├── tests/
├── docs/releasing.md
└── .github/workflows/
```

## License

MIT
