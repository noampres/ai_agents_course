#!/usr/bin/env bash
# Build the image and start Claude Code inside the container.
#  - /workspace          <- named volume "agent-workspace" (no host folders mounted)
#  - /home/agent/.claude <- named volume "agent-claude-config" (CLAUDE_CONFIG_DIR)
#  - tokens (CLAUDE_CODE_OAUTH_TOKEN, GH_TOKEN) come from an env file outside any project;
#    GH_TOKEN is handed to git by the credential helper baked into the image
#  - network: Docker default (open), for now
# Extra args are passed to the container command, e.g. ./run.sh bash
set -euo pipefail

IMAGE=claude-agent
ENV_FILE="${CLAUDE_ENV_FILE:-$HOME/.config/claude-docker/claude.env}"

if [[ ! -f "$ENV_FILE" ]]; then
  echo "Token file not found: $ENV_FILE" >&2
  echo "Create it with:  claude setup-token   then put" >&2
  echo "  CLAUDE_CODE_OAUTH_TOKEN=<token>" >&2
  echo "in that file (chmod 600)." >&2
  exit 1
fi

docker build -t "$IMAGE" "$(dirname "$0")"

exec docker run -it --rm \
  --env-file "$ENV_FILE" \
  -v agent-workspace:/workspace \
  -v agent-claude-config:/home/agent/.claude \
  "$IMAGE" "$@"
