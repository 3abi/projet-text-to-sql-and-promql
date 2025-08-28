
FROM python:3.11-slim
WORKDIR /app
COPY backend /app
COPY frontend /app/static
RUN pip install fastapi[all] httpx psycopg2-binary uvicorn[standard] asyncpg
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
   