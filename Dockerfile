FROM python:3.13-slim

# ENVIRONMENT
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

# SYSTEM USER
RUN groupadd --system --gid 10001 appuser && \
    useradd --system \
      --uid 10001 \
      --gid appuser \
      --shell /bin/bash \
      --no-create-home \
      appuser

# PYTHON DEPENDENCIES
COPY app/requirements.txt .
RUN pip install --no-cache-dir --no-compile -r requirements.txt

# APPLICATION
COPY  --chown=10001:10001 app/ .

# SECURITY
USER 10001

EXPOSE 8080

CMD [ "python", "app.py" ]