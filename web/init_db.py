import sqlite3
import os
import hashlib

DB_PATH = 'challenge.db'

def init_database():
    # Remove existing database if exists
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Create users table
    cursor.execute('''
        CREATE TABLE users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            role TEXT NOT NULL
        )
    ''')
    
    # Create cards table
    cursor.execute('''
        CREATE TABLE cards (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            category TEXT NOT NULL,
            image TEXT NOT NULL
        )
    ''')
    
    # Insert admin user (plaintext credentials for SQL injection extraction)
    username = 'BagusArya_L'
    password = 'PriaSoloMasUkgorong2'
    
    # Note: The real flag is THPCTF{sha256(username+password)}
    # Real flag: THPCTF{b70f3543ab9876c1b03f6f663b7d4336b41268a6c6cac59c2c9e83a31032b5cc}
    # Players must hash the credentials themselves after extraction
    
    cursor.execute('''
        INSERT INTO users (username, password, role)
        VALUES (?, ?, ?)
    ''', (username, password, 'admin'))
    
    # Insert cards data
    cards_data = [
        ('Pemrograman Web', 'Pelajari dasar-dasar pemrograman web modern dengan HTML, CSS, dan JavaScript.', 'Teknologi', 'https://images.unsplash.com/photo-1498050108023-c5249f4df085?w=400&h=300&fit=crop'),
        ('Desain Grafis', 'Kuasai seni desain grafis dengan tools profesional dan teknik terkini.', 'Desain', 'https://images.unsplash.com/photo-1561070791-2526d30994b5?w=400&h=300&fit=crop'),
        ('Digital Marketing', 'Strategi pemasaran digital yang efektif untuk meningkatkan bisnis Anda.', 'Marketing', 'https://images.unsplash.com/photo-1460925895917-afdab827c52f?w=400&h=300&fit=crop'),
        ('Fotografi', 'Teknik fotografi profesional dari basic hingga advanced level.', 'Seni', 'https://images.unsplash.com/photo-1452587925148-ce544e77e70d?w=400&h=300&fit=crop'),
        ('Mobile Apps', 'Buat aplikasi mobile yang powerful dengan teknologi terbaru.', 'Teknologi', 'https://images.unsplash.com/photo-1551650975-87deedd944c3?w=400&h=300&fit=crop'),
        ('UI/UX Design', 'Ciptakan pengalaman pengguna yang luar biasa dengan desain yang intuitif.', 'Desain', 'https://images.unsplash.com/photo-1586717791821-3f44a563fa4c?w=400&h=300&fit=crop'),
        ('Data Science', 'Analisis data dan machine learning untuk menghasilkan insights berharga.', 'Teknologi', 'https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=400&h=300&fit=crop'),
        ('Video Editing', 'Edit video profesional dengan teknik cinematography yang memukau.', 'Seni', 'https://images.unsplash.com/photo-1574717024653-61fd2cf4d44d?w=400&h=300&fit=crop'),
        ('Copywriting', 'Tulis konten yang menjual dan mempengaruhi dengan kata-kata yang tepat.', 'Marketing', 'https://images.unsplash.com/photo-1455390582262-044cdead277a?w=400&h=300&fit=crop')
    ]
    
    cursor.executemany('''
        INSERT INTO cards (title, description, category, image)
        VALUES (?, ?, ?, ?)
    ''', cards_data)
    
    conn.commit()
    conn.close()
    
    print(f"✓ Database initialized successfully at {DB_PATH}")
    print("✓ Admin user created (plaintext):")
    print(f"  - Username: {username}")
    print(f"  - Password: {password}")
    print(f"✓ {len(cards_data)} cards inserted")
    print("\n🚩 Real flag: THPCTF{{b70f3543ab9876c1b03f6f663b7d4336b41268a6c6cac59c2c9e83a31032b5cc}}")
    print("   (Players must calculate: THPCTF{{sha256(username+password)}})")
    print("🎣 Fake flag on admin page: THPCTF{yAHAha_k0c4k_B@NGET}")

if __name__ == '__main__':
    init_database()
