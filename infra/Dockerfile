# SIFT-Workstation-compatible base for the FIND EVIL! agent.
# Final image will derive from sansforensics/sift-workstation:latest;
# pinned to a baseline Python image during scaffold for fast iteration.
FROM python:3.12-slim

# TODO(phase-1): pin SIFT-Workstation base + bundle Volatility 3 / Plaso / Sleuthkit
# TODO(phase-1): mount evidence/ as read-only via compose
# TODO(phase-2): non-root runtime user

WORKDIR /app

COPY pyproject.toml ./
RUN pip install --no-cache-dir -e .

COPY . .

ENTRYPOINT ["./scripts/run.sh"]
