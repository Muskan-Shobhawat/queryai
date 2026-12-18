
from sqlalchemy import inspect
from app.database import readonly_engine


def get_database_schema():

    inspector = inspect(readonly_engine)

    schema = {}

    # Get all table names
    tables = inspector.get_table_names()

    for table in tables:

        # Get column information
        columns = inspector.get_columns(table)

        column_details = []

        for column in columns:
            column_details.append({
                "name": column["name"],
                "type": str(column["type"]),
                "nullable": column["nullable"]
            })

        # Get primary key information
        primary_key = inspector.get_pk_constraint(table)

        # Get foreign key information
        foreign_keys = inspector.get_foreign_keys(table)

        schema[table] = {
            "columns": column_details,
            "primary_key": primary_key["constrained_columns"],
            "foreign_keys": foreign_keys
        }

    return schema
