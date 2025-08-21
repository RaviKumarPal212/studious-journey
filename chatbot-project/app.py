from flask import Flask, render_template, request, jsonify
import json
import nltk

# first time ke liye download karo
# nltk.download('punkt')

app = Flask(__name__)

# Load FAQ data
with open("data.json", "r") as f:
    faq = json.load(f)

def chatbot_response(user_msg):
    user_msg = user_msg.lower()

    for q in faq:
        for keyword in faq[q]["keywords"]:
            if keyword in user_msg:
                return faq[q]["answer"]

    return "Sorry, I don't understand that. Please ask something else."

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def get_bot_response():
    user_msg = request.form["msg"]
    reply = chatbot_response(user_msg)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
