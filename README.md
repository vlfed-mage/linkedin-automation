# LinkedIn Automation with Docker

Python-based LinkedIn automation tool using Playwright. Runs in Docker without requiring Python, pip3, or Playwright installed on your local machine.

## Prerequisites

- Docker Desktop installed on your machine
- Download from: https://www.docker.com/products/docker-desktop

## Project Structure

```
.
├── linkedin-automation.py         # Main automation script
├── requirements.txt               # Python dependencies
├── Dockerfile                     # Docker image configuration
├── docker-compose.yml             # Docker compose configuration
└── README.md                      # This file
```

## Configuration

Before running, update your credentials in `linkedin-automation.py`:

```python
page.fill('input[id="username"]', "your-email@gmail.com")
page.fill('input[id="password"]', "your-password")
```

Also update the search URL according to your needs on line 10.

## How to Run

### Build the Docker image:
```bash
docker compose build
```

### Run the automation:
```bash
docker compose up
```

### Run in detached mode (background):
```bash
docker compose up -d
```

### View logs:
```bash
docker compose logs -f
```

### Stop the automation:
```bash
docker compose down
```

Or stop a running container:
```bash
docker stop <container-id>
```

## Local Development

For debugging, you can run in debug mode to see the browser in action:

```bash
DEBUG=true python3 linkedin-automation.py
```

This runs with `headless=False` and `slow_mo=500` to see what's happening.

Or run normally (headless):
```bash
python3 linkedin-automation.py
```

## What It Does

The script automates LinkedIn connection invitations:

1. Opens LinkedIn and logs in with your credentials
2. Navigates to a search results page (people matching specific criteria)
3. Goes through each page of search results
4. Finds "Invite" buttons for each person
5. Clicks invite buttons to send connection requests
6. Handles pagination to process multiple pages
7. Continues until all pages are processed or no more invite buttons are found

## Important Notes

- The script runs in headless mode (no visible browser window) when in Docker
- Use the debug version locally to see the browser in action
- LinkedIn may block automated activity - use responsibly
- Make sure your LinkedIn account allows connection requests
- Review LinkedIn's Terms of Service before using automation tools
- The script waits between actions to avoid triggering rate limits

## Troubleshooting

### Build fails
Try rebuilding without cache:
```bash
docker compose build --no-cache
```

### Container exits immediately
Check the logs:
```bash
docker compose logs
```

### Check running containers
```bash
docker ps
```

### Playwright/Chromium errors
Make sure Playwright browsers are installed in the Dockerfile (line 34).

## Technologies

- Python 3.11
- Playwright 1.42.0
- Docker
- Chromium (installed via Playwright)
