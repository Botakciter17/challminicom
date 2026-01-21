# SQL Injection CTF Challenge 🚩

CTF challenge dengan SQL injection vulnerability dan honeypot flag strategy.

## 🎯 Challenge Description

**Flag Format:** `THPCTF{sha256(username+password)}`

Find the admin credentials and calculate the flag yourself. Don't trust everything you see! 🎣

## 🐳 Docker Deployment

### Using Docker Compose (Recommended)

```bash
# Build and start
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down
```

### Using Docker

```bash
# Build image
docker build -t sqli-challenge .

# Run container
docker run -d -p 5000:5000 --name sqli_ctf sqli-challenge

# View logs
docker logs -f sqli_ctf

# Stop container
docker stop sqli_ctf
docker rm sqli_ctf
```

## 🚀 Local Development

```bash
# Install dependencies
pip install -r requirements.txt

# Initialize database
python3 init_db.py

# Run application
python3 app.py
```

Access at: `http://localhost:5000`

## 📝 Challenge Info

- **Difficulty**: Medium
- **Category**: Web Exploitation
- **Vulnerability**: UNION-based SQL Injection
- **Special**: Honeypot Flag Detection

### Credentials
- Username: `BagusArya_L`
- Password: `PriaSoloMasUkgorong2`

### Flags
- **Fake Flag** (Honeypot): `THPCTF{yAHAha_k0c4k_B@NGET}`
- **Real Flag**: `THPCTF{b70f3543ab9876c1b03f6f663b7d4336b41268a6c6cac59c2c9e83a31032b5cc}`

## 📖 Solution Guide

See `EXPLOIT_GUIDE.md` for detailed exploitation walkthrough.

## 🔥 King Webtech 2026
"Katakan pada dapur mbg agar tidak perlu masak hari ini, biarkan king web tech yang memasak hari ini 🔥"

*- Fauzan King Webtech 2026*
