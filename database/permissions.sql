
-- Create a restricted database role
-- Run once as a PostgreSQL administrator

CREATE ROLE text_to_sql_reader WITH LOGIN;

-- Set password interactively using psql
\password text_to_sql_reader

-- Grant database connectivity
GRANT CONNECT ON DATABASE ecommerce
TO text_to_sql_reader;

-- Grant schema access
GRANT USAGE ON SCHEMA public
TO text_to_sql_reader;

-- Grant read-only access to demo tables
GRANT SELECT ON TABLE
    public.customers,
    public.orders,
    public.products,
    public.order_items,
    public.payments
TO text_to_sql_reader;

-- Default to read-only transactions
ALTER ROLE text_to_sql_reader
SET default_transaction_read_only = on;

-- Set default query timeout
ALTER ROLE text_to_sql_reader
SET statement_timeout = '10s';

-- Restrict the default schema search path
ALTER ROLE text_to_sql_reader
SET search_path = pg_catalog, public;
