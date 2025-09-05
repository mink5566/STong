import os
from flask import Flask, request, jsonify, render_template
from dotenv import load_dotenv

# Import your function from STong.py
from STong import get_strong_response

# Load environment variables from .env file
load_dotenv()

app = Flask(__name__)

# Route to serve the HTML file
@app.route('/')
def index():
    return render_template('index.html')

# API endpoint to handle user prompts
@app.route('/ask', methods=['POST'])
def ask_strong():
    # Get the JSON data from the request
    data = request.json
    prompt = data.get('prompt')

    if not prompt:
        return jsonify({"error": "No prompt provided"}), 400

    # Get the response from your STong.py module
    response = get_strong_response(prompt)
    return jsonify({"response": response})

if __name__ == '__main__':
    # Add your API key to a .env file for security: GOOGLE_API_KEY="YOUR_API_KEY_HERE"
    if not os.getenv("GOOGLE_API_KEY"):
        print("Error: GOOGLE_API_KEY not found. Please create a .env file.")
    else:
        app.run(debug=True)