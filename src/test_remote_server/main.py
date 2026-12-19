import json
import logging
import os
from pathlib import Path

from fastmcp import FastMCP

from test_remote_server import storage

CATEGORIES_PATH = Path(__file__).with_name("categories.json")
logger = logging.getLogger(__name__)
mcp = FastMCP("ExpenseTracker")


@mcp.tool()
async def add_expense(date: str, amount: float, category: str, subcategory: str = "", note: str = ""):
    """Add an expense. Use YYYY-MM-DD for the date."""
    try:
        expense_id = await storage.add(date, amount, category, subcategory, note)
        return {"status": "success", "id": expense_id, "message": "Expense added successfully"}
    except Exception:
        logger.exception("Could not add expense")
        return {"status": "error", "message": "Expense could not be saved. Check the server storage configuration."}


@mcp.tool()
async def list_expenses(start_date: str, end_date: str):
    """List expenses within an inclusive YYYY-MM-DD date range."""
    try:
        return await storage.query_expenses(start_date, end_date)
    except Exception:
        logger.exception("Could not list expenses")
        return {"status": "error", "message": "Expenses could not be loaded. Check the server storage configuration."}


@mcp.tool()
async def summarize(start_date: str, end_date: str, category: str | None = None):
    """Summarize expenses by category within an inclusive YYYY-MM-DD date range."""
    try:
        return await storage.query_expenses(start_date, end_date, summary=True, category=category)
    except Exception:
        logger.exception("Could not summarize expenses")
        return {"status": "error", "message": "Expenses could not be summarized. Check the server storage configuration."}


@mcp.resource("expense:///categories", mime_type="application/json")
def categories():
    """Return the available expense categories."""
    if CATEGORIES_PATH.exists():
        return CATEGORIES_PATH.read_text(encoding="utf-8")
    return json.dumps({"categories": [
        "Food & Dining", "Transportation", "Shopping", "Entertainment",
        "Bills & Utilities", "Healthcare", "Travel", "Education", "Business", "Other",
    ]})


def main() -> None:
    """Run locally over HTTP."""
    mcp.run(transport="http", host="0.0.0.0", port=int(os.environ.get("PORT", "8000")))


if __name__ == "__main__":
    main()
