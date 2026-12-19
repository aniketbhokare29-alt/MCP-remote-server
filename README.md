# Expense Tracker MCP Server: https://electric-chocolate-salamander.fastmcp.app/mcp

A FastMCP server for adding expenses, listing them by date range, and summarizing spending by category.

## Deploy to FastMCP Cloud 

1. Push this repository to GitHub.
2. In FastMCP Cloud, create a project from the repository.
3. Set the server entrypoint to `src/test_remote_server/main.py:mcp`.
4. Set `DATABASE_URL` to the connection URL for a persistent PostgreSQL database.
5. Deploy. Dependencies are declared in `pyproject.toml` and pinned by `uv.lock`.

The server exposes three tools (`add_expense`, `list_expenses`, `summarize`) and the `expense:///categories` JSON resource.

## Run locally

Requires Python 3.11+ and [uv](https://docs.astral.sh/uv/).

```powershell
uv sync
$env:EXPENSES_DB_PATH = Join-Path (Get-Location) "expenses.db"
uv run test-remote-server
```

The local HTTP MCP endpoint listens on `http://localhost:8000/mcp`. You can override the port with `PORT`.

## Database storage

Set `DATABASE_URL` for PostgreSQL. All server instances using the same database share the expense rows and the database generates their IDs. The server creates the table on first use.

For local use, set `EXPENSES_DB_PATH` to a SQLite file instead. If both variables are set, PostgreSQL takes precedence. Without either variable, expense tools return an error. Use a persistent database for Cloud deployments because instance files can disappear when an instance is replaced.

Existing expenses in an earlier temporary SQLite database are not automatically copied to PostgreSQL. Recover and import that file separately if it is still available.

Dates should use ISO format (`YYYY-MM-DD`) so inclusive date-range queries sort correctly. Amounts are stored as floating-point values.
