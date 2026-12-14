# Use a base image that includes a robust shell environment
FROM python:3.12-alpine

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Install necessary utilities: bash, jq (for JSON processing), and coreutils.
RUN apk update && apk add --no-cache bash jq coreutils docker docker-compose

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Set the working directory inside the container
WORKDIR /app

# Copy the shellbot script and make it executable
COPY shellbot.sh /app/shellbot.sh
RUN chmod +x /app/shellbot.sh

COPY bot.py /app/bot.py

CMD ["python", "bot.py"]
