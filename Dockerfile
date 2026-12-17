FROM python:3.12-slim

WORKDIR /app

COPY . .

CMD ["python3", "batch_runner.py", "data/normal.csv", "results.csv"]
