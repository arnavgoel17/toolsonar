# Contributing to ToolSonar

Thank you for contributing to ToolSonar. The codebase uses a modular plugin layout so new readers and redactors can be added as isolated files.

## Development Setup

1. Install in editable mode with development dependencies:
   ```bash
   pip install -e ".[dev]"
   ```

2. Run the test suite:
   ```bash
   pytest
   ```

3. Run the linter:
   ```bash
   ruff check .
   ```

## Adding Plugins

ToolSonar automatically discovers and loads standalone Python modules from two packages:

- `src/toolsonar/readers/`: Parsers that normalize an input config or `tools/list` payload into ToolSonar's snapshot schema. Each module should expose `read_mcp_config(file_path: str | Path) -> dict[str, Any]`.
- `src/toolsonar/redactors/`: Functions that scrub sensitive patterns before snapshots are written. Each module should expose `redact_sensitive_data(text: str) -> str`.

To add a plugin:

1. Add a new `.py` file inside `src/toolsonar/readers/` or `src/toolsonar/redactors/`.
2. Implement the expected function signature with Python 3.11+ type hints.
3. Add unit tests under `tests/`.
4. Verify `ruff check .` and `pytest` pass before opening a pull request.

## Code Standards

- Use Python 3.11+ type annotations on functions and methods.
- Keep docstrings concise and accurate.
- Ensure `ruff check .` and `pytest` pass cleanly.
- Never commit real credentials or secrets in tests or fixtures; use synthetic test values only.
