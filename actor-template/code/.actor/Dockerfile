FROM python:3.12-slim
WORKDIR /app
COPY main.py .
# On the Apify platform, input arrives via the key-value store; set ACTOR_INPUT or mount storage/ locally.
CMD ["python3", "main.py", "--storage", "/app/storage"]
