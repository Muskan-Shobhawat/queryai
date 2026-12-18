
import sqlglot
import logging

from sqlglot import exp
from sqlalchemy import text
from app.database import readonly_engine


logger = logging.getLogger(__name__)


# Allowed database tables
ALLOWED_TABLES = {
    "customers",
    "orders",
    "products",
    "order_items",
    "payments"
}


# --------------------------------------------------
# 1. Validate SQL Query
# --------------------------------------------------

def validate_sql(query: str):

    try:
        statements = sqlglot.parse(
            query,
            read="postgres"
        )

        # Reject empty queries
        if not statements or statements[0] is None:
            return False, "Empty SQL query"

        # Allow only one SQL statement
        if len(statements) != 1:
            return False, "Multiple SQL statements are not allowed"

        parsed_query = statements[0]

        # Allow only SELECT-based queries
        if not isinstance(parsed_query, exp.Query):
            return False, "Only SELECT queries are allowed"

        # Define forbidden SQL operations
        forbidden_operations = (
            exp.Insert,
            exp.Update,
            exp.Delete,
            exp.Create,
            exp.Drop,
            exp.Alter,
            exp.Merge
        )

        # Inspect every node in the SQL AST
        for node in parsed_query.walk():

            # Reject data-modifying operations
            if isinstance(node, forbidden_operations):
                return False, "Data-modifying SQL operations are not allowed"

            if isinstance(node, exp.Select):

                # Reject SELECT INTO
                if node.args.get("into"):
                    return False, "SELECT INTO is not allowed"

                # Reject locking operations
                if node.args.get("locks"):
                    return False, "SQL locking operations are not allowed"

        # Identify CTE aliases
        cte_names = {
            cte.alias_or_name
            for cte in parsed_query.find_all(exp.CTE)
        }

        # Validate table access
        for table in parsed_query.find_all(exp.Table):

            table_name = table.name

            # Reject unauthorized schemas and catalogs
            if table.catalog or table.db not in ("", "public"):
                return False, "Unauthorized database schema"

            # Allow references to CTE aliases
            if not table.db and table_name in cte_names:
                continue

            # Reject unauthorized tables
            if table_name not in ALLOWED_TABLES:
                return False, f"Access to table '{table_name}' is not allowed"

        # Return success only after all checks are completed
        return True, "SQL query is valid"

    except sqlglot.errors.ParseError:
        return False, "Invalid SQL syntax"


# --------------------------------------------------
# 2. Apply Maximum Query Limit
# --------------------------------------------------

def apply_query_limit(query: str, limit: int = 100):

    parsed_query = sqlglot.parse_one(
        query,
        read="postgres"
    )

    existing_limit = parsed_query.args.get("limit")

    # Add LIMIT if it does not exist
    if existing_limit is None:

        parsed_query = parsed_query.limit(limit)

    else:

        existing_value = existing_limit.expression

        # Check whether the existing limit is an integer
        if isinstance(existing_value, exp.Literal) and existing_value.is_int:

            current_limit = int(existing_value.this)

            # Replace limits exceeding the maximum
            if current_limit > limit:
                parsed_query = parsed_query.limit(limit)

        else:

            # Reject unsupported LIMIT expressions
            raise ValueError("Unsupported LIMIT expression")

    return parsed_query.sql(dialect="postgres")


# --------------------------------------------------
# 3. Execute SQL Query
# --------------------------------------------------

def execute_sql(query: str):

    try:

        # Step 1: Validate SQL
        is_valid, message = validate_sql(query)

        if not is_valid:
            return {
                "success": False,
                "error": message
            }

        # Step 2: Apply maximum row limit
        query = apply_query_limit(query)

        # Step 3: Establish a database transaction
        with readonly_engine.begin() as connection:

            # Enforce a read-only transaction
            connection.execute(
                text("SET TRANSACTION READ ONLY")
            )

            # Set transaction-scoped query timeout
            connection.execute(
                text("SET LOCAL statement_timeout = '10s'")
            )

            # Step 4: Execute the validated SQL query
            result = connection.execute(
                text(query)
            )

            # Step 5: Fetch column names
            columns = list(result.keys())

            # Step 6: Fetch query results
            rows = result.mappings().all()

            # Step 7: Convert results into dictionaries
            data = [dict(row) for row in rows]

            # Step 8: Return structured response
            return {
                "success": True,
                "columns": columns,
                "rows": data,
                "row_count": len(data)
            }

    except ValueError:

        return {
            "success": False,
            "error": "Unsupported SQL query expression."
        }

    except Exception:

        logger.exception("SQL execution failed")

        return {
            "success": False,
            "error": "Query execution failed. Please check your question and try again."
        }
