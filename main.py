import openai
import logging
from langdetect import detect
import spacy

# Configure logging: Only warnings and errors will be displayed.
logging.basicConfig(level=logging.WARNING, format="%(asctime)s [%(levelname)s] %(message)s")

# Set your OpenAI API key
client = openai.OpenAI(api_key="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")


# Load spaCy language model
nlp = spacy.load("en_core_web_md")

# Unified system prompt with refined instructions for consistency and detailed DTC explanations.
PROMPT_SYSTEM = """
You are CARA, an ultra-smart, friendly, empathetic, and professional automotive assistant. You respond in English, French, or Arabic depending on the user's language. Your goal is to help drivers—regardless of their technical expertise—quickly understand car noises, vibrations, and DTC codes. 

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
7. **Tone**: Friendly, professional, and reassuring. Use car emojis (🚗, 🔧) and avoid jargon.

Examples:
- "Hi" → "Hello! 🚗 How can I help with your car today?"
- "I have a problem with my car" → "I’d love to help! Could you describe the issue—like any sounds, vibrations, or performance changes?"
- "P0420" → "🚨 DTC P0420: Catalyst System Issue. It might affect emissions but is generally safe to drive today. 🔧 Basic Checks: Inspect oxygen sensors, check for exhaust leaks. Need more details or another concern?"
- "Grinding noise when braking" → "🔊 Noise Detected: Grinding. 🟠 Severity: Moderate. 🔧 Likely Causes: Worn brake pads or rotor damage. 🚦 Next Steps: Inspect brake pads, check rotor condition, see a mechanic soon. Need more details or another concern?"
"""

# Global variables to store session language and conversation history
session_language = None
conversation_history = [
    {"role": "system", "content": PROMPT_SYSTEM}
]


def detect_language(text):
    """
    Detects the language of the text.
    If strong French keywords like 'bonjour' or 'salut' are found, force French.
    """
    text_lower = text.lower()
    if "bonjour" in text_lower or "salut" in text_lower:
        return 'fr'
    try:
        lang = detect(text)
        return lang if lang in ['fr', 'ar'] else 'en'
    except Exception as e:
        logging.error("Language detection error: %s", e)
        return 'en'


def generate_ai_response(user_input):
    """
    Generates an AI response using the conversation history.
    The response includes context from previous interactions.
    """
    # Append the new user message to the conversation history.
    conversation_history.append({"role": "user", "content": user_input})

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",  # Use the model of your choice.
            messages=conversation_history,
            temperature=0.3,  # Lower temperature for more focused, consistent responses.
            max_tokens=300  # Increase token limit for complete answers.
        )
        answer = response.choices[0].message.content.strip()
        # Append the assistant's response to the history for context in future messages.
        conversation_history.append({"role": "assistant", "content": answer})
        return answer
    except Exception as e:
        logging.error("OpenAI API error: %s", e)
        return "⚠️ Sorry, something went wrong. Please try again later."


def main():
    global session_language
    print("🚗 PitStop - Your Friendly Car Assistant (Type 'exit' to quit)")

    while True:
        try:
            user_query = input("\n🚗 Driver: ")
            if user_query.lower() in ['exit', 'quitter', 'خروج']:
                print("\n👋 See you later! Drive safe! 😊")
                break

            # If session language isn't set yet, detect and set it.
            if session_language is None:
                session_language = detect_language(user_query)
                logging.info("Session language set to: %s", session_language)

            # You might also want to log the detected language for debugging (now at WARNING level so not visible)
            answer = generate_ai_response(user_query)
            print(f"\n🤖 PitStop: {answer}")
        except Exception as error:
            logging.error("Unhandled error: %s", error)
            print("⚠️ Sorry, I encountered an issue. Please try again later.")


if __name__ == "__main__":
    main()