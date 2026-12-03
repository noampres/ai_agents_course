# Sandbox image for running Claude Code as an unprivileged user.
FROM python:3.13-slim

# git for version control, curl + certs to fetch the Claude Code installer.
RUN apt-get update \
    && apt-get install -y --no-install-recommends git curl ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# uv / uvx: copied from the official image (static binaries).
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /usr/local/bin/

# Ordinary user. Pre-create the volume mount points owned by that user, so
# empty named volumes inherit this ownership on first mount.
RUN useradd -m -s /bin/bash agent \
    && mkdir -p /workspace /home/agent/.claude \
    && chown -R agent:agent /workspace /home/agent/.claude

USER agent
ENV HOME=/home/agent \
    PATH="/home/agent/.local/bin:${PATH}" \
    CLAUDE_CONFIG_DIR=/home/agent/.claude

# Native installer, installed into the agent user's home (no root needed).
RUN curl -fsSL https://claude.ai/install.sh | bash \
    && claude --version

WORKDIR /workspace
CMD ["claude"]
