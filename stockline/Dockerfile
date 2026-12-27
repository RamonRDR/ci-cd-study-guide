FROM python:3.12-slim@sha256:df5f432ededef71dda688441d1e57f631b2427541ac6cce5cf65da41745d3f76

WORKDIR /srv
COPY requirements/postgres.txt requirements/postgres.txt
RUN pip install --no-cache-dir --require-hashes -r requirements/postgres.txt \
    && useradd --uid 10001 --no-create-home stockline \
    && install -d -o stockline /data
COPY app app

# Below this line, only what changes in each build.
ARG VERSION=unknown
ARG REVISION=unknown
LABEL org.opencontainers.image.title="stockline" \
      org.opencontainers.image.version="$VERSION" \
      org.opencontainers.image.revision="$REVISION"

ENV PYTHONUNBUFFERED=1 STOCKLINE_HOST=0.0.0.0 STOCKLINE_DB=/data/stockline.db
USER 10001
EXPOSE 8090
HEALTHCHECK --interval=5s --timeout=3s --retries=5 \
    CMD ["python", "-c", "import urllib.request as u; u.urlopen('http://127.0.0.1:8090/health', timeout=2)"]
CMD ["python", "-m", "app.server"]
