# apps/worker/Dockerfile
# Python tooling image for local development on machines where native Python wheels are blocked
# (e.g. Windows Application Control blocking psycopg's DLLs). Used by docker-compose services:
#   worker - arq grading worker (starts sandbox containers through the Docker socket)
#   tools  - one-off commands: sync_problems.py, alembic, validate_problems.py
# Build context = repo root:  docker build -f apps/worker/Dockerfile -t practice-worker .
#
# git: sync / validate run the trusted git solutions in-process (grader.runners.git, problems git-*).
# Node + Univer formula engine (/opt/excel) are included so scripts can run trusted Excel solutions
# in-process (sync computes expected answers); learner formulas only ever run in practice-sandbox-excel.

FROM node:22-bookworm-slim AS excel-engine
WORKDIR /opt/excel
COPY sandboxes/excel/package.json sandboxes/excel/run.mjs sandboxes/excel/functions.mjs ./
RUN npm install --omit=dev --no-audit --no-fund \
    && npm cache clean --force

FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    GRADER_EXCEL_SCRIPT=/opt/excel/run.mjs \
    GRADER_NODE=/usr/local/bin/node

RUN apt-get update \
    && apt-get install -y --no-install-recommends libstdc++6 git \
    && rm -rf /var/lib/apt/lists/*
COPY --from=excel-engine /usr/local/bin/node /usr/local/bin/node
COPY --from=excel-engine /opt/excel /opt/excel

WORKDIR /src
COPY packages/grader packages/grader
COPY apps/worker apps/worker
COPY apps/api apps/api
RUN pip install ./packages/grader ./apps/worker ./apps/api \
    && rm -rf /src

WORKDIR /app
CMD ["arq", "worker.main.WorkerSettings"]
