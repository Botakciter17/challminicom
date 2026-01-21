from flask import Flask, render_template, request, redirect, url_for, session, flash
import sqlite3
import os

app = Flask(__name__)
app.secret_key = 'super_secret_key_for_ctf_challenge_2026'  

DB_PATH = 'challenge.db'

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    # Get all cards by default
    cards = conn.execute('SELECT * FROM cards').fetchall()
    conn.close()
    return render_template('index.html', cards=cards, search_query='')

@app.route('/search')
def search():
    search_query = request.args.get('q', '')
    
    conn = get_db_connection()
    
    if search_query:
        # VULNERABLE SQL INJECTION - Direct string concatenation
        query = f"SELECT * FROM cards WHERE title LIKE '%{search_query}%' OR description LIKE '%{search_query}%' OR category LIKE '%{search_query}%'"
        
        try:
            cards = conn.execute(query).fetchall()
        except sqlite3.Error as e:
            conn.close()
            return render_template('index.html', cards=[], search_query=search_query, error=str(e))
    else:
        cards = conn.execute('SELECT * FROM cards').fetchall()
    
    conn.close()
    return render_template('index.html', cards=cards, search_query=search_query)

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        conn = get_db_connection()
        user = conn.execute(
            'SELECT * FROM users WHERE username = ? AND password = ?',
            (username, password)
        ).fetchone()
        conn.close()
        
        if user:
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['role'] = user['role']
            return redirect(url_for('admin'))
        else:
            flash('Invalid username or password!', 'error')
    
    return render_template('login.html')

@app.route('/admin')
def admin():
    if 'user_id' not in session or session.get('role') != 'admin':
        flash('Access denied! Admin only.', 'error')
        return redirect(url_for('login'))
    

    fake_flag = 'THPCTF{yAHAha_k0c4k_B@NGET}'
    return render_template('admin.html', username=session['username'], flag=fake_flag)

@app.route('/logout')
def logout():
    session.clear()
    flash('Logged out successfully!', 'success')
    return redirect(url_for('index'))

if __name__ == '__main__':
    if not os.path.exists(DB_PATH):
        print("Error: Database not found. Please run 'python3 init_db.py' first.")
    else:
        print("Starting Flask application on http://localhost:5000")
        print("Press CTRL+C to quit")
        app.run(debug=True, host='0.0.0.0', port=5000)
