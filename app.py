from flask import Flask, render_template, request, jsonify
from chatbot_model import chatbot

app = Flask(__name__)

@app.route("/")
def index():
    # Render the main chat interface
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def get_bot_response():
    # Get user message from the frontend
    user_text = request.form.get("msg")
    
    # Get response from our trained model
    response = chatbot.get_response(user_text)
    
    # Return as JSON
    return jsonify({"response": response})

if __name__ == "__main__":
    # Run the Flask development server
    app.run(debug=True, port=5000)
