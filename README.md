# Expense Tracker MCP Server: https://electric-chocolate-salamander.fastmcp.app/mcp

A FastMCP server for adding expenses, listing them by date range, and summarizing spending by category.

## Deploy to FastMCP Cloud 

1. Push this repository to GitHub.
2. In FastMCP Cloud, create a project from the repository.
3. Set the server entrypoint to `src/test_remote_server/main.py:mcp`.
4. Deploy. Dependencies are declared in `pyproject.toml` and pinned by `uv.lock`.

The server exposes three tools (`add_expense`, `list_expenses`, `summarize`) and the `expense:///categories` JSON resource.

## Run locally

Requires Python 3.11+ and [uv](https://docs.astral.sh/uv/).

```powershell
uv sync
uv run test-remote-server
```

The local HTTP MCP endpoint listens on `http://localhost:8000/mcp`. You can override the port with `PORT`.

## Database storage

By default, the SQLite database is created at the system temporary directory as `expenses.db`. Set `EXPENSES_DB_PATH` to choose another writable path. FastMCP Cloud's local filesystem may be ephemeral, so database contents can be lost when an instance is replaced; use an external persistent database for data that must survive redeploys or scale-out.

Dates should use ISO format (`YYYY-MM-DD`) so inclusive date-range queries sort correctly. Amounts are stored as floating-point values.
