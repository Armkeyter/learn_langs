import certifi
import httpx

from models.translation import TranslatePayload, TranslateResponse, TranslationResult, TranslationItem
from settings import settings


async def translate_text(payload: TranslatePayload) -> TranslationResult:
    """Request to translate text to chosen language.

    :param payload: Dictionary with text and language to translate.
    :return: response TranslateResponse with translated text.
    """
    headers = {
        "Content-Type": "application/json",
        "Authorization": settings.DEEPL_API_KEY,
    }
    try:
        async with httpx.AsyncClient(verify=certifi.where()) as client:
            response = await client.post(
                url=settings.DEEPL_API_URL, headers=headers, json=payload.model_dump()
            )
            response.raise_for_status()
            response = TranslateResponse(**response.json())
            translated_items = [TranslationItem(text=t.text) for t in response.translations]
            return TranslationResult(
                original=payload.text,
                translated=translated_items,
                lang=payload.target_lang
            )
    except httpx.HTTPStatusError as e:
        return {"error": e.response.text, "status_code": e.response.status_code}
    except Exception as e:
        return {"Unexpected error": str(e)}
