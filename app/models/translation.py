from pydantic import BaseModel


class TranslationItem(BaseModel):
    """Class to describe one element of translations class"""
    text: str

class TranslateResponse(BaseModel):
    """Class to describe response from translate API"""
    translations: list[TranslationItem]


# Payload model
class TranslatePayload(BaseModel):
    """Class to describe payload to request to translate text"""
    text: list[str]
    target_lang: str

class TranslationResult(BaseModel):
    """Class to shoz result of translations"""
    original: list[str]
    translated: list[TranslationItem]
    lang: str

