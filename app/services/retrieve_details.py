from httpx import AsyncClient, HTTPStatusError
from models.lexemes import SearchLexemeQuery
from settings import settings

async def search_lexeme(payload: SearchLexemeQuery):
    try:
        async with AsyncClient(
            headers={"User-Agent": settings.USER_AGENT},
        ) as client:
            response = await client.get(
                settings.WIKIDATA_WBSEARCHENTITIES_API_ULR,
                params=payload.model_dump()
            )

            print(response.text)
            print(response.is_success)
            if response.is_success:
                return response.json()
            else:
                raise HTTPStatusError(response.text)
    except HTTPStatusError as e:
            return {"error": e.response.text, "status_code": e.response.status_code}
