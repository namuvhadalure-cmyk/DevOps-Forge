# Website Checker – Python Automation

## Project Overview
A Python-based automation tool that checks whether websites are reachable and records their HTTP status codes and response times.

## Features
- Checks single and multiple website URLs.
- Validates HTTP and HTTPS URLs.
- Detects website availability using HTTP status codes.
- Measures response time.
- Handles connection errors and timeouts.
- Stores results in log and CSV files.
- Supports automated execution using Linux Cron.

## Technologies Used
- Python
- Requests
- Linux
- Cron
- Docker

## Project Files
| File | Description |
|---|---|
| `web.py` | Main website checker script |
| `web_backup.py` | Backup script |
| `requirements.txt` | Python dependencies |
| `Dockerfile` | Docker configuration |
| `urls.txt` | Input URLs |
| `results.csv` | Website check results |
| `website_check.log` | Application logs |
| `cron_output.log` | Cron execution output |

## How to Run

```bash
pip install -r requirements.txt
python3 web.py
```

## Docker

```bash
docker build -t website-checker .
docker run website-checker
```

## Learning Outcomes
- Python automation and error handling
- HTTP requests and response monitoring
- Linux command-line operations
- Log management
- Cron job scheduling
- Introduction to Docker

## Project Status
Basic website monitoring automation implemented. Further improvements and testing are ongoing.
