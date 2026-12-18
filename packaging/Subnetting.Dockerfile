FROM python:3.12-slim-bookworm
LABEL org.opencontainers.image.source="https://github.com/Madi007234/CCNA-Cisco"
LABEL org.opencontainers.image.description="Offline 500-case IPv4 and IPv6 subnetting trainer"
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
COPY web /web
USER 10001:10001
EXPOSE 8080
ENTRYPOINT ["python", "-m", "http.server", "8080", "--bind", "0.0.0.0", "--directory", "/web"]
