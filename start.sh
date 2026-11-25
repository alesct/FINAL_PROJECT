#!/bin/sh
set -e

uvicorn backend.main:app --host 127.0.0.1 --port 8000 &

cd frontend
exec streamlit run app.py \
  --server.port "${PORT:-7860}" \
  --server.address 0.0.0.0 \
  --server.headless true \
  --server.enableXsrfProtection false \
  --server.enableCORS false \
  --browser.gatherUsageStats false