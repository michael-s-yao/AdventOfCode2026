FROM ubuntu:22.04

ARG DEBIAN_FRONTEND=noninteractive

RUN apt-get update \
 && apt-get install -y --no-install-recommends \
       make \
       mypy \
       python3 \
 && rm -rf /var/lib/apt/lists/*

WORKDIR /workspace
COPY . ./

CMD ["make", "all"]
