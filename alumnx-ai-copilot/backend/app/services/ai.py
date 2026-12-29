from ..config import settings
try:
    from google import genai
except Exception:
    genai = None

def generate(prompt: str):
    if not settings.gemini_api_key or genai is None:
        return None, 0, 0
    client=genai.Client(api_key=settings.gemini_api_key)
    response=client.models.generate_content(model=settings.gemini_model, contents=prompt)
    usage=getattr(response,"usage_metadata",None)
    inp=getattr(usage,"prompt_token_count",0) or 0
    out=getattr(usage,"candidates_token_count",0) or 0
    return (response.text or ""), inp, out
