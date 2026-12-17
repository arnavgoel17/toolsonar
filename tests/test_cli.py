"""Unit tests for ToolSonar Typer CLI."""

from pathlib import Path

from typer.testing import CliRunner

from toolsonar.cli import app

runner = CliRunner()


def test_cli_help() -> None:
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert "Catch MCP tool-routing regressions" in result.output


def test_cli_snapshot(tmp_path: Path) -> None:
    out_file = tmp_path / "snap.json"
    result = runner.invoke(app, ["snapshot", "examples/demo_v1.json", "-o", str(out_file)])
    assert result.exit_code == 0
    assert out_file.exists()
    assert "3 tools" in " ".join(result.output.split())


def test_cli_xray() -> None:
    result = runner.invoke(app, ["xray", "examples/demo_v1.json"])
    assert result.exit_code == 0
    assert "Tool Schema Token X-ray" in result.output
    assert "Total Context Footprint:" in result.output


def test_cli_scan() -> None:
    clean_result = runner.invoke(app, ["scan", "examples/demo_v1.json"])
    assert clean_result.exit_code == 0
    assert "No confusable tool soup detected" in clean_result.output

    warn_result = runner.invoke(app, ["scan", "examples/demo_v2.json"])
    assert warn_result.exit_code == 0
    assert "search_database" in warn_result.output
    assert "query_db_records" in warn_result.output

    strict_result = runner.invoke(app, ["scan", "examples/demo_v2.json", "--fail-on-soup"])
    assert strict_result.exit_code == 1


def test_cli_test_markdown_and_fail_on_regression(tmp_path: Path) -> None:
    md_out = tmp_path / "pr_comment.md"
    result = runner.invoke(
        app,
        [
            "test",
            "examples/demo_v2.json",
            "examples/routing_tests.yaml",
            "--baseline",
            "examples/demo_v1.json",
            "--output",
            str(md_out),
        ],
    )
    assert result.exit_code == 0
    assert "## ToolSonar Routing Regression Report" in result.output
    assert "FAIL (REGRESSION)" in result.output
    assert "query_db_records" in result.output
    assert md_out.exists()

    fail_result = runner.invoke(
        app,
        [
            "test",
            "examples/demo_v2.json",
            "examples/routing_tests.yaml",
            "--baseline",
            "examples/demo_v1.json",
            "--fail-on-regression",
        ],
    )
    assert fail_result.exit_code == 1
