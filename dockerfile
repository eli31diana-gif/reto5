# Dockerfile mínimo para exponer flake_rate
FROM python:3.12-alpine

RUN pip install flask

COPY app.py /app.py

CMD ["python", "/app.py"]