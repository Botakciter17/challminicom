from flask import Flask, render_template, request, g
import sqlite3
import os

import random
import string

app = Flask(__name__)
DATABASE = 'kingdom.db'
SECRET_FLAG = "THPCTF{H4yd@r_S@N6r4J@_M0nY37}"

def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = sqlite3.connect(DATABASE)
    return db

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

def init_db():
    """Inisialisasi database dummy dengan 1 user admin"""
    with app.app_context():
        db = get_db()
        c = db.cursor()
        c.execute("DROP TABLE IF EXISTS users")
        c.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)")
        
        # Password 8 digit angka acak
        random_password = ''.join(random.choices(string.digits, k=8))
        print(f"[*] Admin Password Generated: {random_password}") # Print ke console agar admin tau
        
        c.execute("INSERT INTO users (username, password) VALUES ('admin', ?)", (random_password,))
        db.commit()

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        db = get_db()
        c = db.cursor()
        
        # --- FIXED AUTH BYPASS, BUT STILL VULNERABLE TO BLIND SQLI ---
        # Query hanya mengambil user berdasarkan username.
        # Password dicek secara manual di Python, sehingga 'admin' -- tidak bisa bypass login.
        # Namun, "username" masih vulnerable terhadap Blind SQL Injection.
        try:
            # VULNERABLE: f-string masih digunakan di sini
            query = f"SELECT * FROM users WHERE username = '{username}'"
            c.execute(query)
            user = c.fetchone()
            
            if user:
                # user[2] adalah kolom password dari database
                db_password = user[2]
                
                # Cek password di Python (Aman dari SQLi Bypass)
                if password == db_password:
                    return render_template('index.html', success=True, flag=SECRET_FLAG)
                else:
                    # User ditemukan (Query SQL True), tapi password salah.
                    # Ini adalah True Condition untuk Boolean Based SQLi.
                    return render_template('index.html', success=False, error="Password salah!")
            else:
                # User tidak ditemukan (Query SQL False).
                # Ini adalah False Condition untuk Boolean Based SQLi.
                return render_template('index.html', success=False, error="User tidak ditemukan!")
                
        except Exception as e:
            # Error generik (mungkin syntax SQL salah)
            return render_template('index.html', success=False, error="Error sistem!")

    return render_template('index.html', success=False)

if __name__ == '__main__':
    if not os.path.exists(DATABASE):
        init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
