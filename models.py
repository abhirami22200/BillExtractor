import base64
import json
import mimetypes
import os

from dotenv import load_dotenv
from openai import OpenAI
import google.generativeai as genai

from prompts import PROMPT

# Load environment variables
load_dotenv()

# Initialize clients
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
gemini_model = genai.GenerativeModel("gemini-2.5-flash")


def extract_openai(image_path):
    """
    Extract receipt information using OpenAI Vision.
    Returns a Python dictionary.
    """

    mime_type, _ = mimetypes.guess_type(image_path)

    with open(image_path, "rb") as f:
        image_bytes = f.read()

    image_base64 = base64.b64encode(image_bytes).decode("utf-8")

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "input_text",
                        "text": PROMPT
                    },
                    {
                        "type": "input_image",
                        "image_url": f"data:{mime_type};base64,{image_base64}"
                    }
                ]
            }
        ]
    )

    text = response.output_text.strip()

    # Remove markdown if model returns ```json
    text = text.replace("```json", "").replace("```", "").strip()

    return json.loads(text)


def extract_gemini(image_path):
    """
    Extract receipt information using Gemini Vision.
    Returns a Python dictionary.
    """

    mime_type, _ = mimetypes.guess_type(image_path)

    with open(image_path, "rb") as f:
        image_bytes = f.read()

    response = gemini_model.generate_content(
        [
            PROMPT,
            {
                "mime_type": mime_type,
                "data": image_bytes
            }
        ]
    )

    text = response.text.strip()

    # Remove markdown if Gemini returns ```json
    text = text.replace("```json", "").replace("```", "").strip()

    return json.loads(text)