FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Buat direktori untuk database jika belum ada (optional, tapi good practice)
# Database akan dibuat saat app pertama kali jalan oleh init_db()
EXPOSE 5000

CMD ["python", "app.py"]
