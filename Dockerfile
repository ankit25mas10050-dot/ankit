# 1. Python image use karein
FROM python:3.9-slim

# 2. Container mein folder banayein
WORKDIR /app

# 3. Apni files copy karein
COPY requirements.txt .
COPY app.py .

# 4. Libraries install karein
RUN pip install --no-cache-dir -r requirements.txt

# 5. Program run karein
CMD ["python", "app.py"]