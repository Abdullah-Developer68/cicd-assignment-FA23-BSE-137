# Selenium test agent: Python + Selenium + pytest + Chromium + ChromeDriver
FROM python:3.12-slim

RUN apt-get update \
    && apt-get install -y --no-install-recommends chromium chromium-driver \
    && rm -rf /var/lib/apt/lists/*

RUN pip install --no-cache-dir selenium==4.27.1 pytest==8.3.4

ENV CHROME_BIN=/usr/bin/chromium \
    CHROMEDRIVER=/usr/bin/chromedriver \
    BASE_URL=http://staging-site \
    REPORTS_DIR=/tests/reports \
    HOME=/tmp

WORKDIR /tests
COPY test_site.py /tests/test_site.py

CMD ["pytest", "-v", "--junitxml=/tests/reports/junit.xml", "test_site.py"]
