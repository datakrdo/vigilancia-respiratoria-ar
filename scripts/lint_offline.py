"""Run `sqlfluff lint` with no warehouse, for CI on pull requests.

    uv run python scripts/lint_offline.py lint models/ analyses/ tests/

sqlfluff's dbt templater asks the warehouse which tables exist before compiling. Here that
answer is always "none", so it never connects.

shortcut: the `is_incremental()` branches are not linted; lint with a real profile for those.
"""

from dbt.adapters.databricks.impl import DatabricksAdapter
from sqlfluff.cli.commands import cli

DatabricksAdapter.set_relations_cache = lambda *args, **kwargs: None
DatabricksAdapter.get_relation = lambda *args, **kwargs: None

cli()
