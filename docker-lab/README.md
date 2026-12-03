# docker-lab: Claude Code in a container

Image: `python:3.13-slim` + git, uv, Claude Code, running as the non-root user `agent`.

## Setup (once)
1. On the laptop: `claude setup-token`
2. Store the token outside any project:
   ```bash
   mkdir -p ~/.config/claude-docker
   echo 'CLAUDE_CODE_OAUTH_TOKEN=<token>' > ~/.config/claude-docker/claude.env
   chmod 600 ~/.config/claude-docker/claude.env
   ```

## Run
```bash
./run.sh          # builds the image, starts claude in /workspace
./run.sh bash     # shell instead
```

## Design
- `/workspace` is the named volume `agent-workspace`. No host folder is mounted: a bind mount
  is shared both ways, so a file the agent writes (a git hook, a Makefile) could later run on the laptop.
- `~/.claude` is the named volume `agent-claude-config`, and `CLAUDE_CONFIG_DIR` points to it,
  so first-run answers and settings survive `--rm`.
- The token comes in via `--env-file` and is never part of the image.
- The network is left open (Docker default) for now.
