FROM python:3.12-bookworm AS builder



WORKDIR /app
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        gcc \
        wget \
        gnupg \
        xvfb \
    && rm -rf /var/lib/apt/lists/*


ENV VENV_PATH=/opt/venv
RUN python -m venv $VENV_PATH
ENV PATH="$VENV_PATH/bin:$PATH"

COPY requirements.txt .

RUN $VENV_PATH/bin/pip install --upgrade pip
RUN $VENV_PATH/bin/pip wheel --no-cache-dir --wheel-dir /app/wheels -r requirements.txt


FROM python:3.12-bookworm

WORKDIR /app

ENV VENV_PATH=/opt/venv
ENV PATH="$VENV_PATH/bin:$PATH"

COPY --from=builder /opt/venv /opt/venv
COPY --from=builder /app/wheels /wheels
COPY --from=builder /app/requirements.txt .

RUN pip install playwright==1.56.0 && \
    playwright install --with-deps

RUN $VENV_PATH/bin/pip install --no-cache /wheels/*


COPY . .

CMD ["python", "main.py"]
