FROM python:3.14-slim

WORKDIR /app

COPY src ./src
COPY run.py sample-jobs.json ./

ENV PYTHONPATH=/app/src
ENV PYTHONDONTWRITEBYTECODE=1

CMD ["python", "run.py"]
