import os
from flask import Flask, jsonify
from dotenv import load_dotenv

app = Flask(__name__)
load_dotenv()

DBurlcd ~/ = os.getenv("DATABASE_URL")

@app.route('/')
def index():
    data = "Welcome to JRM III!"
    return jsonify(data)

@app.route('/about')
def about():
    data = "This is page is about JRM III game design and character development."
    return jsonify(data)

@app.route('/contact')
def contact():
    data = "You can contact us at contact@jrm3.com"
    return jsonify(data)



if __name__ == '__main__':
    app.run(debug=True, port=8000)
