from fastmcp import FastMCP

router = FastMCP(name="dev-python")


def _python_uv_content() -> str:
    return """\
# Python/uv Conventions

## Package Manager
- Always use `uv`; never invoke `pip` directly
- Add a runtime dependency:   `uv add <package>`
- Add a dev-only dependency:  `uv add --dev <package>`
- Remove a dependency:        `uv remove <package>`
- Sync from lockfile:         `uv sync`
- Run a script or tool:       `uv run <script>`
- Run a module:               `uv run -m path.to.module`
- Upgrade a package:          `uv add <package>@latest`
- Always commit `uv.lock` to version control

## Project Initialization
```
uv init <project-name>   # creates pyproject.toml, .python-version, main.py
cd <project-name>
uv add <deps...>
```

## Project Layout (src layout preferred for installable packages)
```
project/
├── pyproject.toml      # single source of truth: metadata + deps
├── uv.lock             # committed lockfile
├── .python-version     # pins Python version for uv
├── src/
│   └── <package>/
│       └── __init__.py
└── tests/
```
For simple scripts or servers (non-installable), a flat layout is fine.

## pyproject.toml Conventions
- Use `[project]` table for metadata (PEP 621)
- Set `requires-python` explicitly (e.g. `>=3.13`)
- Do not manually pin versions in `pyproject.toml`; let `uv add` manage them
- Dev tools (pytest, ruff, mypy) go under `[dependency-groups] dev`

## Python Style
- Follow PEP 8; use `ruff` for linting and formatting (`uv add --dev ruff`)
- Use type annotations everywhere; validate with `mypy` (`uv add --dev mypy`)
- Prefer `pathlib.Path` over `os.path`
- Prefer f-strings over `.format()` or `%`
- Use `tomllib` (stdlib ≥3.11) for reading TOML files
- Prefer dataclasses or Pydantic models over raw dicts for structured data

## Running Tools
```
uv run ruff check .          # lint
uv run ruff format .         # format
uv run mypy src/             # type-check
uv run pytest                # tests
```
"""


@router.prompt
def python_uv() -> str:
    """Python project setup and conventions using uv as the package manager."""
    return _python_uv_content()


@router.tool
def get_python_uv_conventions() -> str:
    """Return Python/uv project conventions and best practices."""
    return _python_uv_content()
