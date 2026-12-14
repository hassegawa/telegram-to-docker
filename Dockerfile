FROM python:3.12-alpine

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

RUN apk add --no-cache bash jq coreutils docker docker-compose

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY --chmod=755 shellbot.sh /app/shellbot.sh
COPY bot.py /app/bot.py

CMD ["python", "bot.py"]