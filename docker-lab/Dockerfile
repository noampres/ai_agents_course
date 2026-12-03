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

# (after the Claude install so that layer stays cached when this changes)
USER root
# git credential helper for github.com: at push/fetch time it prints the
# token from the GH_TOKEN environment variable (passed in via --env-file).
# The token is never written to disk: not in the remote URL, not in
# .git/config, not in a credential store. Single quotes keep $GH_TOKEN
# unexpanded here, so it is read only when git calls the helper.
RUN git config --system credential.https://github.com.helper \
      '!f() { test "$1" = get || exit 0; test -n "$GH_TOKEN" || exit 0; echo username=x-access-token; echo "password=$GH_TOKEN"; }; f' \
    && git config --system credential.https://github.com.useHttpPath false \
    && git config --system user.name "claude-agent (container)" \
    && git config --system user.email "agent@container.invalid" \
    && git config --system init.defaultBranch main

USER agent

WORKDIR /workspace
CMD ["bash"]
