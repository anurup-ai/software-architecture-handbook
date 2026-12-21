
# ============================================================
# DOCKERFILE - FASTAPI APPLICATION
# ============================================================

# 1. Select the base image
FROM python:3.12-slim

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy dependency definition
COPY requirements.txt .

# 4. Install application dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy application source code
COPY app/ ./app/

# 6. Document the port used by the application
EXPOSE 8000

# 7. Start the FastAPI application
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
