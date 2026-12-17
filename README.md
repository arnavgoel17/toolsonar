# ToolSonar

ToolSonar is an open-source Python CLI and GitHub Action for detecting MCP (Model Context Protocol) tool-routing regressions and confusable tools ("tool soup") after upstream server updates.

Existing MCP tooling checks whether a server's tool definition text changed (lockfiles) or whether tool responses changed (replay). ToolSonar checks agent-side tool-routing stability: when a server modifies tool descriptions or introduces overlapping tools, does a query still route to the expected tool? ToolSonar runs completely offline with zero API keys, using deterministic BM25 ranking and local tokenization.

## Features

- **Snapshot (`toolsonar snapshot`)**: Reads MCP `tools/list` JSON or server configurations and writes a deterministic, redacted snapshot.
- **Token X-ray (`toolsonar xray`)**: Measures per-tool schema token cost using an offline tokenizer to surface context-window bloat.
- **Tool Soup Scanner (`toolsonar scan`)**: Computes BM25 similarity across tool descriptions to flag confusable tool pairs.
- **Routing Regression Tests (`toolsonar test`)**: Evaluates YAML routing assertions (`query` -> `expected_tool`) against a snapshot, diffs routing flips against a `--baseline` snapshot, and outputs a Markdown report suitable for pull request comments.
- **Plugin Directories (`readers/`, `redactors/`)**: Automatically discovers standalone Python modules dropped into `src/toolsonar/readers/` and `src/toolsonar/redactors/`.

## Installation

```bash
pip install .
# Or editable install with development dependencies
pip install -e ".[dev]"
```

Requires Python 3.11 or newer.

## Quickstart

Sample fixtures are included in `examples/` so you can test every command offline:

```bash
# 1. Create clean, redacted snapshots
toolsonar snapshot examples/demo_v1.json -o snapshot_v1.json
toolsonar snapshot examples/demo_v2.json -o snapshot_v2.json

# 2. Inspect per-tool token footprint
toolsonar xray snapshot_v2.json

# 3. Scan for confusable tool pairs
toolsonar scan snapshot_v2.json --threshold 0.65

# 4. Run routing tests and report flips vs baseline (outputs Markdown)
toolsonar test snapshot_v2.json examples/routing_tests.yaml --baseline snapshot_v1.json
```

## GitHub Action Integration

Run ToolSonar in CI to catch routing regressions on pull requests and generate a Markdown summary for PR comments:

```yaml
name: ToolSonar CI

on:
  pull_request:
    paths:
      - 'mcp-servers/**'

jobs:
  routing-regression:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'
      - name: Install ToolSonar
        run: pip install .
      - name: Run Routing Regression Test
        run: |
          toolsonar test current_snapshot.json tests/routing.yaml \
            --baseline baseline_snapshot.json \
            --fail-on-regression > toolsonar-report.md
```

## Contributing

Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for local setup, plugin authoring, and testing guidelines.

## License

Apache-2.0. See [LICENSE](LICENSE).
