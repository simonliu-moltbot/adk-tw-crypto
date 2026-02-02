FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV PYTHONPATH=/app

CMD ["adk", "web", "tw_crypto", "--port", "8000", "--host", "0.0.0.0"]
