FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PORT=8000 \
    MODEL_PATH=/app/app/artifacts/model.json

WORKDIR /app

COPY pyproject.toml README.md ./
COPY app ./app
COPY scripts ./scripts

RUN python -m pip install --upgrade pip \
    && python -m pip install . \
    && python -m scripts.train_model --output "$MODEL_PATH" \
    && python -m scripts.quantization_experiment \
        --model "$MODEL_PATH" \
        --report /app/app/artifacts/quantization_report.json \
        --max-accuracy-drop 0.03 \
    && groupadd --system appgroup \
    && useradd --system --gid appgroup --home-dir /nonexistent appuser \
    && chown -R appuser:appgroup /app

USER appuser

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=3s --start-period=10s --retries=3 \
    CMD python -c "from urllib.request import urlopen; urlopen('http://127.0.0.1:8000/health/ready', timeout=2)"

CMD ["sh", "-c", "python -m uvicorn app.main:app --host 0.0.0.0 --port $PORT"]
