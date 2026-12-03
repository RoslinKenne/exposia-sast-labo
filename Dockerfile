FROM ubuntu:latest
ADD https://example.com/app.tar.gz /app/
USER root
RUN apt-get update && apt-get install -y curl
CMD ["/app/run.sh"]
