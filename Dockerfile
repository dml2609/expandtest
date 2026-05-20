FROM mcr.microsoft.com/playwright/python:v1.60.0-jammy

WORKDIR /app

COPY . /app

RUN pip install --no-cache-dir --root-user-action=ignore -r requirements.txt

CMD ["pytest", "-s", "-v"]
