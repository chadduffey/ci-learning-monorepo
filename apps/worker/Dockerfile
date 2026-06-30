FROM python:3.13-slim

WORKDIR /app

COPY src ./src
COPY run.py sample-jobs.json ./

ENV PYTHONPATH=/app/src
ENV PYTHONDONTWRITEBYTECODE=1

CMD ["python", "run.py"]
