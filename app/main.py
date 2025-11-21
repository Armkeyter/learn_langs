import logging
from fastapi import FastAPI, Query
from models.lexemes import SearchLexemeQuery
from models.translation import TranslatePayload
from services.translation import translate_text
from services.retrieve_details import search_lexeme


logging.basicConfig(
    level=logging.DEBUG,  # show debug and above
    format="%(levelname)s %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)

app = FastAPI()


@app.get("/")
async def root():
    """Main page"""
    return {"message": "Hello World"}


@app.get("/translate")
async def translate(
    text: list[str] = Query(..., description="Text to translate"), lang: str = "EN"
):
    """Request to translate text and return translated text.

    :param text: text to translate
    :param lang: prefered language to translate to
    :return: Response with original and translated text.
    """
    payload = TranslatePayload(text=text, target_lang=lang)
    translated_text = await translate_text(payload)
    return translated_text

@app.post("/search")
async def search_word(payload: SearchLexemeQuery = Query(..., description="Search word")):
    search_result = await search_lexeme(payload)
    return search_result
