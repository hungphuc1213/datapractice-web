# sandboxes/sql/Dockerfile
# Build from the repo root:  docker build -f sandboxes/sql/Dockerfile -t practice-sandbox-sql .
# Runtime limits (network none, read-only rootfs, tmpfs /tmp and /out, memory, pids, cap-drop)
# are applied by apps/worker/worker/sandbox.py, not here (architecture §7).
#
# Each container runs ONE test: grader-run copies the pre-initialized cluster below into /tmp,
# starts PostgreSQL on a Unix socket only (no TCP), loads the test's CSVs, runs the learner query
# as an unprivileged role in a READ ONLY transaction, writes /out, and stops the cluster.
FROM postgres:16-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    HOME=/tmp \
    PG_BIN=/usr/lib/postgresql/16/bin

RUN apt-get update \
    && apt-get install -y --no-install-recommends python3 python3-venv \
    && rm -rf /var/lib/apt/lists/*

COPY packages/grader /opt/grader-src
RUN python3 -m venv /opt/venv \
    && /opt/venv/bin/pip install /opt/grader-src \
    && rm -rf /opt/grader-src \
    && useradd --uid 10001 --no-create-home --shell /usr/sbin/nologin sandbox \
    && mkdir -p /opt/pg-template \
    && chown 10001 /opt/pg-template

USER 10001
# Initialize the cluster once at build time; at runtime it is copied (fast) instead of initdb (slow).
RUN ${PG_BIN}/initdb -D /opt/pg-template/data -U grader -A trust -E UTF8 --locale=C --no-sync --no-instructions

ENV PATH=/opt/venv/bin:${PG_BIN}:${PATH} \
    GRADER_PG_BIN=${PG_BIN} \
    GRADER_PG_TEMPLATE=/opt/pg-template/data \
    SQL_SOURCE_DIALECT=postgres

WORKDIR /tmp
ENTRYPOINT ["grader-run"]
CMD ["--type", "sql", "--job", "/job", "--data", "/data", "--out", "/out"]
