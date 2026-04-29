# pytest-api-tests-demo-docker

API test suite built with **pytest** and **requests**, containerized with Docker, and automated via GitHub Actions.

<img width="829" height="364" alt="image" src="https://github.com/user-attachments/assets/6b5732e1-19ea-4e5e-b8e5-44e8f2742d6a" />


## Stack

- Python 3.11
- pytest + pytest-html + pytest-xdist
- jsonschema for response validation
- Docker + Docker Compose
- GitHub Actions (manual trigger with environment selection)

## Project Structure

```
.
├── .github/workflows/api-tests.yml   # CI pipeline
├── tests/
│   ├── conftest.py                   # Shared fixtures
│   ├── test_posts.py                 # /posts endpoint tests
│   └── test_users.py                 # /users endpoint tests
├── utils/
│   └── assertions.py                 # Custom assertion helpers
├── data/
│   └── golden_payloads.json          # Reference payloads
├── dockerfile
├── docker-compose.yml
├── pytest.ini
└── requirements.txt
```

## Running Locally

**With Docker (recommended):**
```bash
docker-compose up --build
```

**Without Docker:**
```bash
pip install -r requirements.txt
pytest tests/ -v
```

Test reports are written to `reports/report.html`.

## GitHub Actions

The workflow is triggered manually via **workflow_dispatch** with an `environment` input (`staging` or `production`). It builds the Docker image, runs the full suite, and uploads the HTML report as an artifact.
