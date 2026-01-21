from flask import Flask, render_template, request, redirect, url_for, session
import sqlite3
import os

app = Flask(__name__)
app.secret_key = 'super_secret_key_for_ctf_challenge_2024'

DATABASE = 'ctf.db'

def init_db():
    """Initialize database with admin user"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    # Create users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    ''')
    
    # Insert admin user
    try:
        cursor.execute("INSERT INTO users (username, password) VALUES ('admin', 'FaUzAANJuara1LKS')")
        conn.commit()
    except sqlite3.IntegrityError:
        pass  # Admin already exists
    
    conn.close()

@app.route('/')
def index():
    """RPG dialog home page"""
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Vulnerable login page with SQL injection"""
    if request.method == 'POST':
        username = request.form.get('username', '')
        password = request.form.get('password', '')
        
        # FILTER: Reject inputs containing spaces (to make challenge harder)
        if ' ' in username or ' ' in password:
            return render_template('login.html', error='Login gagal!')
        
        # INTENTIONALLY VULNERABLE SQL INJECTION (Boolean-based blind SQLi)
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        
        # Vulnerable query - directly concatenating user input
        query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
        
        try:
            cursor.execute(query)
            user = cursor.fetchone()
            conn.close()
            
            if user:
                # User authenticated
                session['user_id'] = user[0]
                session['username'] = user[1]
                
                # Check if admin
                if user[1] == 'admin':
                    return redirect(url_for('admin'))
                else:
                    return redirect(url_for('rejected'))
            else:
                return render_template('login.html', error='Login gagal!')
        except sqlite3.Error as e:
            conn.close()
            return render_template('login.html', error='Login gagal!')
    
    return render_template('login.html')

@app.route('/register', methods=['POST'])
def register():
    """Register new user"""
    username = request.form.get('username', '')
    password = request.form.get('password', '')
    
    if not username or not password:
        return render_template('login.html', error='Username dan password harus diisi!')
    
    if username.lower() == 'admin':
        return render_template('login.html', error='Username admin tidak bisa digunakan!')
    
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    try:
        cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
        conn.commit()
        conn.close()
        return render_template('login.html', success='Registrasi berhasil! Silakan login.')
    except sqlite3.IntegrityError:
        conn.close()
        return render_template('login.html', error='Username sudah digunakan!')

@app.route('/admin')
def admin():
    """Admin page - shows the flag"""
    if 'username' not in session or session['username'] != 'admin':
        return redirect(url_for('login'))
    
    return render_template('admin.html')

@app.route('/rejected')
def rejected():
    """Regular user rejection page"""
    if 'username' not in session:
        return redirect(url_for('login'))
    
    return render_template('rejected.html')

@app.route('/logout')
def logout():
    """Logout user"""
    session.clear()
    return redirect(url_for('index'))

if __name__ == '__main__':
    # Initialize database on first run
    if not os.path.exists(DATABASE):
        init_db()
    
    # Run in production mode for Docker, debug mode for local development
    debug_mode = os.getenv('FLASK_ENV') != 'production'
    app.run(debug=debug_mode, host='0.0.0.0', port=5000)
