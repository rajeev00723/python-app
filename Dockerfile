FROM python:3.10-alpine
COPY requirements.txt .

# Use apk for Alpine images
RUN apk add --no-cache curl

RUN pip install --no-cache-dir -r requirements.txt

COPY src/ src/
CMD ["python", "src/app.py"]
