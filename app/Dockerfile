# ---- Base image ----
FROM python:3.12-slim

# ---- Working directory di dalam container ----
WORKDIR /usr/src/app

# ---- Copy dependency file dulu supaya layer cache Docker efisien ----
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ---- Copy source code aplikasi ----
COPY . .

# ---- Buat user non-root demi keamanan ----
RUN useradd -m appuser
USER appuser

# ---- Expose port aplikasi ----
EXPOSE 5000

# ---- Healthcheck otomatis ----
HEALTHCHECK --interval=30s --timeout=3s CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')" || exit 1

# ---- Command untuk menjalankan aplikasi ----
CMD ["python", "app.py"]
