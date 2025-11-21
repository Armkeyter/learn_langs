from typing import Annotated

from pydantic import BaseModel, Field


class SearchLexemeQuery(BaseModel):
    search: str = Field(..., description="Search word")
    language: Annotated[str, Field(
        "fr",
        pattern=r"^[a-z]{2}$",
        description="2-letter lowercase language code"
    )]
    type: str = Field("lexeme", description="Lexeme type")
    format: str = Field("json", description="Lexeme format")
    action: str = Field("wbsearchentities", description="Action to execute")