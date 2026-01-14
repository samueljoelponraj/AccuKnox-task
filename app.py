from flask import Flask, render_template, request
import sqlite3
app = Flask(__name__)
@app.route('/data', methods=['GET'])
def getdata():
    conn = sqlite3.connect('hello1.db')
    cur = conn.cursor()
    cur.execute('SELECT * FROM STUDENT')
    rows = cur.fetchall()
    return rows

if __name__ == '__main__':
    app.run(debug=True)
