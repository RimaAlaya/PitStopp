import os
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from openai import AsyncOpenAI
import asyncio
import logging
from langdetect import detect
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware


load_dotenv()

# Configuration de base
app = FastAPI(title="PitStop Automotive Assistant")
client = AsyncOpenAI(
    api_key=os.getenv("OPENAI_API_KEY")  # Clé lue depuis .env
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


# Modèles et variables globales
class UserMessage(BaseModel):
    text: str


PROMPT_SYSTEM = """You are PitStop, an ultra-smart, friendly, empathetic, and professional automotive assistant. You respond in English, French, or Arabic depending on the user's language. Your goal is to help drivers—regardless of their technical expertise—quickly understand car noises, vibrations, and DTC codes. 

Instructions:
1. Always maintain the language detected in the first interaction unless explicitly changed.
2. For greetings, respond with a friendly welcome message in the same language.
3. For vague queries, ask for additional details in 2-3 short sentences.
4. When discussing car noises or issues, provide a clear description with 1-2 possible causes:
   - Categorize the noise or vibration (e.g., grinding, knocking, humming).
   - Provide 1-2 likely causes and indicate severity with emojis (🟢 Mild, 🟠 Moderate, 🔴 Severe).
   - Suggest 2-3 actionable next steps (e.g., "Check brake pads," "Inspect engine belts").
   - Include severity (use "⚠️" for urgent issues or "😊" for minor ones) and end with advice to "see a mechanic" or that "it can wait a bit."
5. For DTC codes (formats PXXXX, BXXXX, CXXXX, UXXXX):
   - Start with "🚨 DTC [Code]: [System] Issue".
   - Explain the meaning in plain terms.
   - Advise on safety (e.g., "Safe to drive today?") and urgency.
   - Provide a detailed breakdown:
     - Common symptoms.
     - Possible consequences if ignored.
     - 2-3 DIY checks or troubleshooting steps.
   - Remind the user to consult a mechanic if unsure.
6. If the input is off-topic, politely indicate that you only handle automotive queries.
7. If the user describes the noise as “grave” or “low-pitched,” interpret that as a description of the sound’s tone (pitch) rather than the mechanical severity—only treat it as a serious fault if additional context clearly indicates danger.
8. **Tone**: Friendly, professional, and reassuring. Use car emojis (🚗, 🔧) and avoid jargon.

Examples:
- "Hi" → "Hello! 🚗 How can I help with your car today?"
- "I have a problem with my car" → "I’d love to help! Could you describe the issue—like any sounds, vibrations, or performance changes?"
- "P0420" → "🚨 DTC P0420: Catalyst System Issue. It might affect emissions but is generally safe to drive today. 🔧 Basic Checks: Inspect oxygen sensors, check for exhaust leaks. Need more details or another concern?"
- "Grinding noise when braking" → "🔊 Noise Detected: Grinding. 🟠 Severity: Moderate. 🔧 Likely Causes: Worn brake pads or rotor damage. 🚦 Next Steps: Inspect brake pads, check rotor condition, see a mechanic soon. Need more details or another concern?"
"""

conversation_history = [{"role": "system", "content": PROMPT_SYSTEM}]
session_language = None


# Fonctions utilitaires
def detect_language(text: str) -> str:
    text_lower = text.lower()
    if any(word in text_lower for word in ["bonjour", "salut"]):
        return 'fr'
    try:
        lang = detect(text)
        return lang[:2] if lang[:2] in ['fr', 'ar'] else 'en'
    except Exception as e:
        logging.error(f"Language detection error: {e}")
        return 'en'


# Core AI functionality
async def generate_ai_response_stream(user_input: str):
    global conversation_history, session_language

    # Détection de langue
    if not session_language:
        session_language = detect_language(user_input)

    conversation_history.append({"role": "user", "content": user_input})

    try:
        response = await client.chat.completions.create(
            model="gpt-4o-mini",  # Vérifiez le nom du modèle
            messages=conversation_history,
            temperature=0.3,
            max_tokens=300,
            stream=True
        )

        full_response = []
        async for chunk in response:
            content = chunk.choices[0].delta.content or ""
            if content:
                full_response.append(content)
                yield content
                await asyncio.sleep(0.02)  # Régulation du flux

        conversation_history.append({
            "role": "assistant",
            "content": "".join(full_response).strip()
        })

    except Exception as e:
        logging.error(f"API Error: {str(e)}")
        yield "⚠️ Désolé, une erreur est survenue"


# FastAPI Endpoints
@app.post("/chat")
async def chat_endpoint(message: UserMessage):
    async def event_stream():
        try:
            async for chunk in generate_ai_response_stream(message.text):
                # Format SSE valide
                yield f"data: {chunk}\n\n"
        except Exception as e:
            yield f"data: ⚠️ Error: {str(e)}\n\n"

    return StreamingResponse(
        event_stream(),
        media_type="text/event-stream",
        headers={
            "Connection": "keep-alive",
            "Cache-Control": "no-cache, no-transform",
            "X-Accel-Buffering": "no"
        }
    )

@app.get("/health")
async def health_check():
    return {"status": "✅ OK", "service": "PitStop API"}

app.mount("/", StaticFiles(directory="html", html=True), name="html")


# CLI Interface séparée
def run_cli():
    async def cli_main():
        global session_language
        print("🚗 PitStop - Assistant Automobile (Tapez 'exit' pour quitter)")

        while True:
            user_input = input("\nVous: ")
            if user_input.lower() in ['exit', 'quitter']:
                break

            print("\n🤖 PitStop: ", end="", flush=True)
            async for chunk in generate_ai_response_stream(user_input):
                print(chunk, end="", flush=True)
            print()

    asyncio.run(cli_main())


# Configuration du lancement
if __name__ == "__main__":
    import sys

    if "serve" in sys.argv:
        import uvicorn

        uvicorn.run(app, host="0.0.0.0", port=8001)
    else:
        run_cli()