FROM kalilinux/kali-rolling

RUN apt-get update && apt-get install -y \
    bash \
    curl \
    netcat-openbsd \
    nmap \
    dnsutils \
    iputils-ping \
    openssl \
    python3 \
    python3-pip \
    ffuf \
    nano \
    vim \
    procps \
    iproute2 \
    && apt-get clean

WORKDIR /workspace

CMD ["/bin/bash"]
