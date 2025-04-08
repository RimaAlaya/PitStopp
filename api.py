from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import logging
from main import generate_ai_response, detect_language, session_language  # Import necessary functions

app = FastAPI(title="PitStop Automotive Assistant API")

# Define a request model for input validation.
class Message(BaseModel):
    user_input: str

@app.post("/chat")
async def chat_endpoint(message: Message):
    global session_language  # Maintain session language across interactions
    user_input = message.user_input

    if user_input.lower() in ['exit', 'quitter', 'خروج']:
        return {"response": "👋 See you later! Drive safe! 😊"}

    # If session language is not set, detect and set it.
    if session_language is None:
        session_language = detect_language(user_input)
        logging.info("Session language set to: %s", session_language)

    # Process the user input using the chatbot logic.
    try:
        response = generate_ai_response(user_input)
        return {"response": response}
    except Exception as e:
        logging.error("Error processing chat: %s", e)
        raise HTTPException(status_code=500, detail="Internal server error.")

# To run the API server:
# uvicorn api:app --reload
