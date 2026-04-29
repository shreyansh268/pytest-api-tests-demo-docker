FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

ENV PYTHONPATH=/app:$PYTHONPATH
COPY . .
CMD ["pytest", "tests/", "-n", "auto", "--dist=loadfile", "-v"]
