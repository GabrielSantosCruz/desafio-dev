FROM python:3.12-alpine

WORKDIR /app

COPY process.py .
COPY data.json .

CMD ["python", "process.py"]