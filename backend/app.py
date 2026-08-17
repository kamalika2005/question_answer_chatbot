from flask import Flask, request, jsonify
from flask_cors import CORS

from gemini_ai import ask_gemini


app = Flask(__name__)

CORS(app)


# Conversation memory
chat_history = []


@app.route("/")
def home():

    return "KnowBot AI Backend Running"


@app.route("/ask", methods=["POST"])
def ask():

    global chat_history

    try:

        data = request.get_json()

        if not data:

            return jsonify({
                "answer": "Please send a question.",
                "source": "KnowBot AI",
                "confidence": "0%",
                "history": chat_history
            })


        question = data.get(
            "question",
            ""
        ).strip()


        mode = data.get(
            "mode",
            "smart"
        )


        if not question:

            return jsonify({
                "answer": "Please type a question.",
                "source": "KnowBot AI",
                "confidence": "0%",
                "history": chat_history
            })


        # Ask Gemini
        answer = ask_gemini(
            question,
            chat_history
        )


        # Save conversation
        chat_history.append({

            "question": question,

            "answer": answer

        })


        # Keep last 20 conversations
        chat_history = chat_history[-20:]


        return jsonify({

            "answer": answer,

            "source": "Generative AI",

            "confidence": "AI",

            "history": chat_history

        })


    except Exception as e:

        print("SERVER ERROR:", e)


        return jsonify({

            "answer":
            "Sorry, something went wrong.",

            "source":
            "Server Error",

            "confidence":
            "0%",

            "history":
            chat_history

        }), 500


@app.route("/clear", methods=["POST"])
def clear_chat():

    global chat_history

    chat_history = []


    return jsonify({

        "message":
        "Chat cleared successfully."

    })


if __name__ == "__main__":

    app.run(

        host="127.0.0.1",

        port=5000,

        debug=True

    )