import os

from dotenv import load_dotenv
from google import genai


# Load .env from the project root
load_dotenv(
    os.path.join(
        os.path.dirname(os.path.dirname(__file__)),
        ".env"
    )
)


# Get Gemini API key
API_KEY = os.getenv("GEMINI_API_KEY")


if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY is missing. "
        "Please check the .env file."
    )


# Create Gemini client
client = genai.Client(
    api_key=API_KEY
)


def ask_gemini(question, history=None):

    history = history or []


    conversation = ""


    # Add previous conversation
    for item in history[-10:]:

        conversation += (
            "User: "
            + str(item.get("question", ""))
            + "\n"
        )

        conversation += (
            "KnowBot AI: "
            + str(item.get("answer", ""))
            + "\n\n"
        )


    prompt = f"""
You are KnowBot AI, a friendly and intelligent
question-answering assistant.

Answer questions naturally and clearly.

You can answer:
- Greetings
- General questions
- Educational questions
- Programming questions
- AI and ML questions
- Science questions
- Everyday questions
- Explanations
- Step-by-step questions

If the user says "hi", "hello", or similar,
respond naturally and friendly.

Use the previous conversation when it helps
understand the user's question.

Previous conversation:
{conversation}

Current question:
{question}

Give a helpful answer.
"""


    try:

        response = client.models.generate_content(

            model="gemini-3.6-flash",

            contents=prompt

        )


        answer = response.text


        if not answer:

            return "Sorry, I couldn't generate an answer."


        return answer.strip()


    except Exception as e:

        print("Gemini error:", e)

        return (
            "Sorry, I am having trouble connecting "
            "to the AI service right now."
        )