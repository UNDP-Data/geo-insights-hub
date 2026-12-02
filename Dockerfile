FROM ghcr.io/prefix-dev/pixi:bookworm-slim

# 1. Install system utilities (git is required for sparse checkout and GitPython)
RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

ENV PYTHONUNBUFFERED=1
WORKDIR /app

# 2. Install locked Pixi environment (cached layer)
COPY pixi.toml pixi.lock ./
RUN --mount=type=cache,target=/root/.cache/rattler \
    pixi install --locked

# 2.a install RAPIDA
RUN --mount=type=cache,target=/root/.cache/rattler \
    pixi add "numpy<2" "gdal>=3.12.0" libgdal-netcdf "h5py>=3.16.0" osmium-tool && \
    pixi add --pypi rapida --git https://github.com/UNDP-Data/rapida.git --branch main

ENV CONDA_PREFIX="/app/.pixi/envs/default"
ENV PATH="/app/.pixi/envs/default/bin:$PATH"

# 3. Copy application source tree (contains src/insightshub and src/marimohub)
COPY src/ ./src/

# 4. Patch Marimo and link /workspace
RUN python3 /app/src/marimohub/patch.py && \
    ln -s /workspace /app/workspace

EXPOSE 80

# Expose both /app and /app/src for module imports (insightshub, marimohub)
ENV PYTHONPATH=/app/src:/app

# Default to production (false) unless --build-arg dev=true is passed
ARG dev=false
ENV DEV_MODE=${dev}

CMD ["sh", "-c", "if [ \"$DEV_MODE\" = \"true\" ]; then exec uvicorn insightshub.server:app --host 0.0.0.0 --port 80 --reload --reload-dir /app/src --proxy-headers --forwarded-allow-ips=\"*\" ; else exec uvicorn insightshub.server:app --host 0.0.0.0 --port 80 --proxy-headers --forwarded-allow-ips=\"*\"; fi"]