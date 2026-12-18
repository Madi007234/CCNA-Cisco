FROM python:3.12-slim-bookworm
LABEL org.opencontainers.image.source="https://github.com/Madi007234/CCNA-Cisco"
LABEL org.opencontainers.image.description="Offline CCNA practice console and configuration checker"
COPY app /opt/ccna
ENV PYTHONPATH=/opt/ccna PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1
WORKDIR /work
USER 10001:10001
ENTRYPOINT ["python", "-m", "ccna"]
CMD ["list"]
