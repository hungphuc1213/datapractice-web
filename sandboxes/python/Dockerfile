# sandboxes/python/Dockerfile
# Build from the repo root:  docker build -f sandboxes/python/Dockerfile -t practice-sandbox-python .
# Runtime limits (network none, read-only rootfs, tmpfs /tmp and /out, memory, pids, cap-drop)
# are applied by apps/worker/worker/sandbox.py, not here (architecture §7).
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    HOME=/tmp \
    MPLCONFIGDIR=/tmp

# pandas + numpy come with grader; learners' solve(df) may import them.
COPY packages/grader /opt/grader-src
RUN pip install /opt/grader-src numpy \
    && rm -rf /opt/grader-src \
    && useradd --uid 10001 --no-create-home --shell /usr/sbin/nologin sandbox

USER 10001
WORKDIR /tmp

ENTRYPOINT ["grader-run"]
CMD ["--type", "python", "--job", "/job", "--data", "/data", "--out", "/out"]
