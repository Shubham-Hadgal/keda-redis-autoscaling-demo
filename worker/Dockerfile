FROM python:3.11-slim

# Keeps Python from buffering stdout — we see logs immediately
ENV PYTHONUNBUFFERED=1

WORKDIR /app

# Install only what we need — keeps image small
RUN pip install --no-cache-dir redis==5.0.1

COPY app.py .

CMD ["python", "app.py"]
