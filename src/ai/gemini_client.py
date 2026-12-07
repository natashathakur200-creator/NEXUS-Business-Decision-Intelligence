import os
from google import genai
from google.genai import errors


def generate_gemini_insights(prompt):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is missing. Configure it before using Gemini.")

    try:
        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        if not response.text:
            raise RuntimeError("Gemini returned an empty response.")

        return response.text

    except errors.APIError as exc:
        if exc.code == 503:
            raise RuntimeError("Gemini is temporarily unavailable. Your NEXUS business analysis is still available.") from exc
        elif exc.code == 429:
            raise RuntimeError("Gemini API quota reached. Please try again later. Your NEXUS business analysis is still available.") from exc
        elif exc.code in (401, 403):
            raise RuntimeError("Gemini authentication or permission error. Please check API key settings.") from exc
        else:
            raise RuntimeError(f"Gemini API error ({exc.code}). Your NEXUS business analysis is still available.") from exc
