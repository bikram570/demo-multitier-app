#!/usr/bin/env python3
import os
from flask import Flask, jsonify, request
import MySQLdb
from dotenv import load_dotenv

load_dotenv(".env")

app = Flask(__name__)

def get_db_connection():
    return MySQLdb.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        passwd=os.getenv("DB_PASS"),
        db=os.getenv("DB_NAME")
    )

@app.route('/api/users', methods=['GET', 'POST'])
def users():
    conn = get_db_connection()
    cursor = conn.cursor()
    if request.method == 'POST':
        data = request.get_json()
        cursor.execute("INSERT INTO users(name, email) VALUES(%s, %s)", (data['name'], data['email']))
        conn.commit()
        conn.close()
        return jsonify({'status': 'success'})
    else:
        cursor.execute("SELECT * FROM users")
        users = cursor.fetchall()
        conn.close()
        return jsonify(users)

if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000) 
