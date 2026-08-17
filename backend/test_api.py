import requests


url = "http://127.0.0.1:5000/ask"


data = {
   "question": "Who created Python?",
    "mode": "ir"
}


try:

    response = requests.post(
        url,
        json=data
    )


    print("STATUS CODE:", response.status_code)

    print("CONTENT TYPE:",
          response.headers.get("Content-Type"))

    print("\nSERVER RESPONSE:")

    print(response.text)


except requests.exceptions.ConnectionError:

    print("❌ Flask server is not running.")

except Exception as e:

    print("❌ Error:", e)