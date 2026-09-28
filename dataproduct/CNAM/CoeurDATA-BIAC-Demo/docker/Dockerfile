# cnam-erasme-5m-loader — batch loader image for the CNAM CoeurDATA BIAC demo.
# Generates 5M synthetic Erasme rows (incl. an AES-256-GCM encrypted column)
# and loads them into an Iceberg schema on the Starburst "pga" cluster.
#
# Single-stage build: the image only needs pip-installed wheels at runtime,
# no compiled build artifacts of its own, so a multi-stage split buys little
# here — kept simple on purpose.

FROM python:3.11-slim

# Runtime env — connection/secret VALUES are injected at deploy time via a
# Kubernetes Secret (see ../k8s-secret-template.yaml), never baked into the
# image or the Dockerfile.
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

# Pin reasonable, recent versions for reproducible builds.
RUN pip install --no-cache-dir \
        pandas==2.2.3 \
        numpy==2.1.3 \
        faker==30.8.2 \
        sqlalchemy==2.0.36 \
        trino==0.331.0 \
        cryptography==43.0.3

COPY cnam-erasme-5m-loader.py .

# Run as non-root — least privilege for a batch job with no need for root.
RUN useradd --uid 10001 --shell /usr/sbin/nologin --no-create-home loader
USER 10001

ENTRYPOINT ["python3", "cnam-erasme-5m-loader.py"]
CMD []
