
import logging

from fastapi import APIRouter, HTTPException, Request
from app.limiter import limiter
from pydantic import BaseModel, Field

from app.services.llm_service import generate_sql
from app.services.sql_service import execute_sql


logger = logging.getLogger(__name__)


router = APIRouter(
    prefix="/query",
    tags=["Text-to-SQL"]
)


class QueryRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=3,
        max_length=2000,
        description="Natural language question"
    )


@router.post("/")
@limiter.limit("5/minute")
def generate_query(request: Request, payload: QueryRequest):

    try:

        # Step 1: Generate structured AI response
        ai_response = generate_sql(payload.question)

        # Step 2: Check whether the request is allowed
        if not ai_response["allowed"]:

            return {
                "success": False,
                "question": payload.question,
                "generated_sql": None,
                "error": ai_response["reason"] or
                         "This request is not permitted."
            }

        # Step 3: Extract generated SQL
        sql_query = ai_response["sql"]

        # Step 4: Ensure SQL was generated
        if not sql_query or not sql_query.strip():

            return {
                "success": False,
                "question": payload.question,
                "generated_sql": None,
                "error": "Unable to generate a valid SQL query."
            }

        # Step 5: Validate and execute SQL
        result = execute_sql(sql_query)

        # Step 6: Return the final response
        return {
            "question": payload.question,
            "generated_sql": sql_query,
            **result
        }

    except Exception:

        logger.exception("Failed to process user query")

        raise HTTPException(
            status_code=500,
            detail="Something went wrong while processing your query."
        )
