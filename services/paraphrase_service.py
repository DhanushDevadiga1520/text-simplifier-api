import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def paraphrase_text(text: str):
    try:
        if not text.strip():
            return "No text found in image."

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "user",
                    "content": f"Paraphrase and simplify this text:\n{text}"
                }
            ]
        )

        return response.choices[0].message.content.strip()

    except Exception as e:
        raise Exception(f"Paraphrase Error: {str(e)}")