FROM python:3.13-alpine
LABEL authors="Atoro Desu"

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN pip install --upgrade pip
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

RUN python manage.py collectstatic --noinput
RUN python manage.py migrate

CMD ["gunicorn", "--workers", "5", "-k", "uvicorn.workers.UnivornWorker", "--bind", "0.0.0.0:8000", "rocket_audit.asgi:application"]