# Squid proxy, built on the Debian base already used for the agent
# (avoids pulling another image from Docker Hub).
FROM python:3.13-slim
RUN apt-get update \
    && apt-get install -y --no-install-recommends squid \
    && rm -rf /var/lib/apt/lists/*
EXPOSE 3128
# Squid runs as the unprivileged user "proxy", which cannot write to the
# container's stdout, so it logs to files and this prints them instead.
# Config and allowlist are mounted read-only by compose.yaml.
CMD ["sh", "-c", "rm -f /run/squid.pid; squid -f /etc/squid/squid.conf && exec tail -n +1 -F /var/log/squid/cache.log /var/log/squid/access.log"]
