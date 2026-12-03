# sandboxes/excel/Dockerfile
# Build from the repo root:  docker build -f sandboxes/excel/Dockerfile -t practice-sandbox-excel .
# Runtime limits (network none, read-only rootfs, tmpfs /tmp and /out, memory, pids, cap-drop)
# are applied by apps/worker/worker/sandbox.py, not here (architecture §7).
#
# Each container runs ONE test: `grader-run --type excel` (Python: answer checks, typed test data,
# answer table -> result.arrow) starts `node /opt/excel/run.mjs` (Univer formula engine) as the formula engine.

# Stage 1: Node + Univer formula engine (network is only used here, at build time).
FROM node:22-bookworm-slim AS engine
WORKDIR /opt/excel
COPY sandboxes/excel/package.json sandboxes/excel/run.mjs sandboxes/excel/functions.mjs ./
RUN npm install --omit=dev --no-audit --no-fund \
    && npm cache clean --force

# Stage 2: runtime = Python grader + the node binary + the engine folder.
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    HOME=/tmp \
    GRADER_EXCEL_SCRIPT=/opt/excel/run.mjs \
    GRADER_NODE=/usr/local/bin/node

RUN apt-get update \
    && apt-get install -y --no-install-recommends libstdc++6 \
    && rm -rf /var/lib/apt/lists/*
COPY --from=engine /usr/local/bin/node /usr/local/bin/node
COPY --from=engine /opt/excel /opt/excel
COPY packages/grader /opt/grader-src
RUN pip install /opt/grader-src \
    && rm -rf /opt/grader-src \
    && node --version \
    && node /opt/excel/functions.mjs SUMIFS XLOOKUP UNIQUE > /dev/null \
    && useradd --uid 10001 --no-create-home --shell /usr/sbin/nologin sandbox

USER 10001
WORKDIR /tmp

ENTRYPOINT ["grader-run"]
CMD ["--type", "excel", "--job", "/job", "--data", "/data", "--out", "/out"]
