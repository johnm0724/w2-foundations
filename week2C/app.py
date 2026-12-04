import os
from flask import Flask, jsonify
from dotenv import load_dotenv

app = Flask(__name__)
load_dotenv()
 
DBurlcd = os.getenv("DATABASE_URL")

def get_db_connection():
    # row_factory=dict_row returns rows as dictionaries (e.g., {"id": 1, "title": "..."})
    return psycopg.connect(DB_URL, row_factory=dict_row)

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

@app.route('/users')
def users():
    try:
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                # Example: querying a specific row or page content
                cur.execute("SELECT * FROM pages WHERE slug = %s;", ("users",))
                row = cur.fetchone()
        return jsonify(row)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
#updating in progress

if __name__ == '__main__':
    app.run(debug=True, port=8000)
