# Release guide

## 1. Rename the example project

Update the distribution name, import package, URLs, CLI entry point, metadata, and workflow environment URLs. Confirm that the chosen distribution name is available on both TestPyPI and PyPI.

## 2. Configure Trusted Publishing

Create a pending publisher for the first release, or add a publisher to an existing project.

For TestPyPI:

- Owner: `zzjun4ai`
- Repository: `pypi-template`
- Workflow: `publish-testpypi.yml`
- Environment: `testpypi`

For PyPI:

- Owner: `zzjun4ai`
- Repository: `pypi-template`
- Workflow: `publish-pypi.yml`
- Environment: `pypi`

If the repository or workflow is renamed, update these values on PyPI as well. No PyPI API token is required.

## 3. Test the package locally

```bash
python -m pip install -e ".[dev]"
python -m ruff check .
python -m pytest --cov
python -m build
python -m twine check --strict dist/*
```

Inspect both the `.tar.gz` source distribution and `.whl` wheel under `dist/` before publishing.

## 4. Publish to TestPyPI

Open GitHub Actions and manually run **Publish to TestPyPI**. Test the uploaded package in a clean virtual environment:

```bash
python -m pip install --index-url https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ zzjun-pypi-template
pypi-template TestPyPI
```

The extra index allows dependencies that may not exist on TestPyPI to come from PyPI. Do not use this mixed-index command for security-sensitive production installation.

## 5. Publish to PyPI

1. Update the version in `pyproject.toml`.
2. Update `CHANGELOG.md`.
3. Commit and push after CI passes.
4. Create a Git tag matching the version, for example `v0.1.0`.
5. Create and publish a GitHub Release from that tag.

Publishing the GitHub Release triggers `publish-pypi.yml`.
