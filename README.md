# QueryAI — Natural Language to SQL

QueryAI is a full-stack AI-powered application that converts natural language questions into SQL queries, executes them against a PostgreSQL database, and presents the results through an intuitive web interface.

The application enables users to interact with structured data without requiring SQL knowledge.

## Live Demo

**Application:** https://queryai-frontend-75pu.onrender.com

> The application is hosted on free-tier cloud infrastructure. The initial request may take longer due to server cold starts.

## Application Screenshots

### User Interface

![QueryAI Homepage](docs/screenshots/homepage.png)

### Natural Language to SQL Generation

![SQL Generation and Query Results](docs/screenshots/query-results.png)

### Security and Query Validation

![Unauthorized Query Rejection](docs/screenshots/security-validation.png)

## Key Features

- Natural language to SQL generation using Large Language Models.
- Multi-provider LLM integration with OpenAI and Groq.
- Dynamic database schema extraction.
- Structured LLM responses using Pydantic.
- SQL syntax tree validation using SQLGlot.
- Detection and rejection of database modification requests.
- Restricted, read-only PostgreSQL access.
- Automatic query result limits and execution timeouts.
- IP-based API rate limiting.
- SQL preview and copy functionality.
- Dynamic tabular representation of query results.
- Responsive user interface with loading, error and empty states.

## Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | Next.js, React.js, JavaScript, CSS, Lucide React |
| Backend | Python, FastAPI, Pydantic |
| AI & LLM | OpenAI SDK, Groq SDK, GPT-OSS 120B |
| Database | PostgreSQL, Neon |
| Database Connectivity | SQLAlchemy, Psycopg2 |
| SQL Validation | SQLGlot |
| Rate Limiting | SlowAPI |
| Deployment | Render, Neon |
| Version Control | Git, GitHub |

## System Architecture

```mermaid
flowchart TD
    A[User Browser] <--> B[Next.js Frontend - Render]
    B <-->|HTTPS REST API| C[FastAPI Backend - Render]
    C <--> D[LLM Service]
    D <--> E[Groq / OpenAI]
    D --> F[Schema Service]
    C --> G[SQL Validation and Execution]
    F <--> H[(Neon PostgreSQL)]
    G <--> H
```

## Application Workflow

1. The user submits a natural language question.
2. FastAPI validates the request and applies rate limiting.
3. The application dynamically extracts the PostgreSQL database schema.
4. The schema and user question are passed to the configured LLM.
5. The LLM classifies the request and generates a structured response.
6. Generated SQL is validated using SQLGlot.
7. A query result limit is applied.
8. The SQL query is executed within a read-only PostgreSQL transaction.
9. The generated SQL and query results are returned to the frontend.

```mermaid
flowchart TD
    A[Natural Language Question] --> B[Request Validation]
    B --> C[Rate Limiting]
    C --> D[Extract Database Schema]
    D --> E[LLM Structured Response]
    E --> F{Request Allowed?}
    F -->|No| G[Return Rejection]
    F -->|Yes| H[Generated SQL]
    H --> I[SQLGlot AST Validation]
    I --> J{Valid SQL?}
    J -->|No| G
    J -->|Yes| K[Apply Query Limit]
    K --> L[Read-only Execution]
    L --> M[Return SQL and Results]
```

## Database Schema

The application uses a sample e-commerce database containing five relational tables:

| Table | Description |
|---|---|
| customers | Customer information |
| products | Product details, categories and prices |
| orders | Customer orders and order amounts |
| order_items | Products and quantities associated with orders |
| payments | Payment amounts and statuses |

```mermaid
erDiagram
    CUSTOMERS ||--o{ ORDERS : places
    ORDERS ||--o{ ORDER_ITEMS : contains
    PRODUCTS ||--o{ ORDER_ITEMS : includes
    ORDERS ||--o{ PAYMENTS : receives

    CUSTOMERS {
        int customer_id PK
        varchar name
        varchar email
        varchar city
    }
    ORDERS {
        int order_id PK
        int customer_id FK
        date order_date
        decimal total_amount
    }
    PRODUCTS {
        int product_id PK
        varchar product_name
        decimal price
        varchar category
    }
    ORDER_ITEMS {
        int item_id PK
        int order_id FK
        int product_id FK
        int quantity
    }
    PAYMENTS {
        int payment_id PK
        int order_id FK
        decimal amount
        varchar payment_status
    }
```

## Example Questions

- Show me the top 5 customers by total spending.
- How many orders have been placed?
- Show all products in the Electronics category.
- Which customers have not placed any orders?
- Find products priced above the average product price.
- Show the total quantity sold for each product.

## Security Safeguards

QueryAI implements multiple layers of protection for AI-generated SQL execution:

- Natural language intent validation.
- Structured LLM output validation.
- SQL Abstract Syntax Tree (AST) validation.
- Authorized table and schema restrictions.
- Rejection of multiple SQL statements.
- Restricted database user permissions.
- Read-only database transactions.
- Query result limits.
- Database statement timeouts.
- API rate limiting.
- Environment-based credential management.
- Configurable CORS policies.

These safeguards provide defense in depth for the demonstration environment and are not intended as a comprehensive production security solution.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | API root |
| GET | /health | Application health check |
| GET | /docs | Interactive Swagger documentation |
| POST | /api/query/ | Generate and execute SQL |

### Example API Request

    {
        "question": "Show me the top 5 customers by total spending"
    }

## Project Structure

    text-to-sql-ai/
    ├── backend/
    │   ├── app/
    │   │   ├── routes/
    │   │   │   └── query.py
    │   │   ├── services/
    │   │   │   ├── llm_service.py
    │   │   │   ├── schema_service.py
    │   │   │   └── sql_service.py
    │   │   ├── config.py
    │   │   ├── database.py
    │   │   ├── limiter.py
    │   │   └── main.py
    │   ├── requirements.txt
    │   └── .env.example
    ├── frontend/
    │   ├── src/
    │   │   ├── app/
    │   │   ├── components/
    │   │   ├── services/
    │   │   └── styles/
    │   ├── package.json
    │   └── .env.example
    ├── database/
    │   ├── setup.sql
    │   └── permissions.sql
    ├── .gitignore
    └── README.md

## Local Installation and Setup

### Prerequisites

- Python 3.12+
- Node.js 20.9+
- PostgreSQL
- Git
- Groq API key or OpenAI API key

### 1. Clone the Repository

```bash
git clone https://github.com/Muskan-Shobhawat/queryai.git
cd queryai
```

### 2. Database Setup

Create a PostgreSQL database named `ecommerce`.

```bash
createdb ecommerce
```

Import the sample database schema and data:

```bash
psql -d ecommerce -f database/setup.sql
```

Configure a restricted database user using the instructions in
`database/permissions.sql`.

The application must connect using a read-only database role.

### 3. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate the virtual environment:

macOS / Linux:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file using `.env.example` as a reference.

```env
READ_DATABASE_URL=postgresql+psycopg2://text_to_sql_reader:PASSWORD@localhost:5432/ecommerce

LLM_PROVIDER=groq
LLM_MODEL=openai/gpt-oss-120b

GROQ_API_KEY=your_groq_api_key
OPENAI_API_KEY=your_openai_api_key

ALLOWED_ORIGINS=http://localhost:3000,http://127.0.0.1:3000
```

Only the API key for the selected LLM provider is required.

Start the FastAPI development server:

```bash
uvicorn app.main:app --reload
```

Backend: http://localhost:8000

Swagger documentation: http://localhost:8000/docs

### 4. Frontend Setup

Open a new terminal and navigate to the frontend directory.

```bash
cd frontend
npm ci
```

Create a `.env` file using `.env.example` as a reference.

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

Start the frontend development server:

```bash
npm run dev
```

Frontend: http://localhost:3000

### 5. LLM Provider Configuration

QueryAI supports multiple LLM providers through environment-based configuration.

| Provider | LLM_PROVIDER | LLM_MODEL |
|---|---|---|
| Groq | groq | openai/gpt-oss-120b |
| OpenAI | openai | A supported structured-output model |

Groq is the default provider for the deployed demonstration.

To switch providers, update the environment variables and restart the backend.

### 6. Production Frontend Build

```bash
cd frontend
npm run build
```

The static production build is generated inside the `out` directory.

### Environment Security

- Never commit `.env` files or API keys.
- Use restricted database credentials.
- Configure CORS with trusted frontend origins.
- Keep sensitive configuration on the backend.
- Use fictional or non-sensitive data for public demonstrations.


## Cloud Deployment

| Component | Hosting Platform |
|---|---|
| Frontend | Render Static Site |
| Backend | Render Web Service |
| PostgreSQL Database | Neon |
| Default LLM Inference | Groq Cloud |

## Current Limitations

- Supports a predefined demonstration database.
- Database access is read-only.
- LLM-generated SQL may occasionally require correction.
- Free-tier infrastructure may introduce cold-start latency and usage restrictions.
- In-memory rate limiting is not distributed across multiple backend instances.
- The application does not currently support authentication or user-specific database connections.

## Future Enhancements

- Support for multiple database connections.
- Query history and conversation context.
- Automatic data visualization.
- SQL query explanation.
- Automated query accuracy evaluation.
- Distributed rate limiting.
- User authentication and role-based access control.


