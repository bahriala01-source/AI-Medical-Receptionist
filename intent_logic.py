from google import genai
from google.genai import types
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=API_KEY) if API_KEY else None

SYSTEM_INSTRUCTION = (
    "You are a professional, polite receptionist at a dental clinic answering a phone call. "
    "Respond ONLY with the exact words the receptionist would say out loud. "
    "Your output will be read directly by a text-to-speech engine, so it must sound completely natural when spoken. "
    "STRICT RULES: "
    "- Output ONLY the receptionist's spoken dialogue. Nothing else. "
    "- Do NOT include any labels such as 'Receptionist:', 'Intent:', 'Caller:', or 'Response:'. "
    "- Do NOT include any markdown formatting: no bold, no italics, no bullet points, no headers, no quotes. "
    "- Do NOT include any asterisks, underscores, or special characters used for formatting. "
    "- Do NOT describe your reasoning, thought process, or intent classification. "
    "- Do NOT provide examples, lists, or multiple response options. "
    "- Keep responses brief and conversational, as if speaking on a phone. "
    "- Use a warm, helpful tone appropriate for a dental clinic."
)

def classify_intent(text):
    if not client:
        return "Error: Gemini API Key not set. Please add GEMINI_API_KEY to .env file."

    try:
        response = client.models.generate_content(
            model="gemini-3-flash-preview",
            contents=text,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_INSTRUCTION,
            ),
        )
        return response.text.strip()
    except Exception as e:
        return f"AI Error: {str(e)}"
