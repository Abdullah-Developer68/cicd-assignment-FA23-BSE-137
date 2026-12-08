# cicd-assignment-FA23-BSE-137

Cloud Computing Lab Assignment 3 (BCT Sem 7th). Abdullah, FA23-BSE-137.

A small web page with its own Selenium tests and a Jenkins pipeline that deploys it only when the tests pass.

| File | Purpose |
|---|---|
| `index.html` | The web page: name, roll number, a button that shows a message, and a text box with a Submit button |
| `Dockerfile` | Serves the page with nginx |
| `tests/Dockerfile` | Selenium test agent: Python, Selenium, pytest, Chromium and ChromeDriver |
| `tests/test_site.py` | 5 Selenium tests: title, heading, name and roll number, button click, text box input |
| `Jenkinsfile` | Checkout, Package, Start Staging, Test, Deploy |

## Run it by hand

```bash
docker network create cicd-net
docker build -t cicd-site .
docker build -t cicd-test-agent tests
docker run -d --name manual-site --network cicd-net -p 8081:80 cicd-site
docker run --rm --network cicd-net --shm-size=1g \
  -e BASE_URL=http://manual-site -v "$PWD/reports:/tests/reports" cicd-test-agent
```

The JUnit report is written to `reports/junit.xml` and the test screenshot to `reports/screenshots/`.
