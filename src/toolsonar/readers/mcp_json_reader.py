"""Standard reader plugin for MCP tools/list JSON and server configurations."""

import json
from pathlib import Path
from typing import Any


def read_mcp_config(file_path: str | Path) -> dict[str, Any]:
    """Read and normalize an MCP server JSON config or tools/list response."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"MCP config file not found: {path}")

    data = json.loads(path.read_text(encoding="utf-8"))

    if isinstance(data, list):
        return {
            "server_name": "unknown-mcp-server",
            "version": "0.0.0",
            "tools": data,
        }

    if isinstance(data, dict) and "tools" not in data and isinstance(data.get("result"), dict):
        tools = data["result"].get("tools", [])
        return {
            "server_name": data.get("server_name", "jsonrpc-server"),
            "version": data.get("version", "1.0.0"),
            "tools": tools,
        }

    if isinstance(data, dict) and isinstance(data.get("tools"), list):
        return data

    raise ValueError(f"Unsupported MCP JSON structure in {path}")
