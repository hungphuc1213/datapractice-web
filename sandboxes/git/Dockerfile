# sandboxes/git/Dockerfile
# Build from the repo root:  docker build -f sandboxes/git/Dockerfile -t practice-sandbox-git .
# Git problems (decision 2026-12-01): grader-run --type git builds the starting repository from
# /data/setup.csv in /tmp, runs the learner's git commands and writes the repository state.
# Runtime limits (network none, read-only rootfs, tmpfs /tmp and /out, memory, pids, cap-drop)
# are applied by apps/worker/worker/sandbox.py, not here (architecture §7).
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    HOME=/tmp

RUN apt-get update \
    && apt-get install -y --no-install-recommends git \
    && rm -rf /var/lib/apt/lists/*

COPY packages/grader /opt/grader-src
RUN pip install /opt/grader-src \
    && rm -rf /opt/grader-src \
    && useradd --uid 10001 --no-create-home --shell /usr/sbin/nologin sandbox

USER 10001
WORKDIR /tmp

ENTRYPOINT ["grader-run"]
CMD ["--type", "git", "--job", "/job", "--data", "/data", "--out", "/out"]
