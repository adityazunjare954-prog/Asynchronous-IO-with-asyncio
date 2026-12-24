# Asynchronous IO with asyncio

## Project
Hospital Appointment Booking

## Description
This project demonstrates asynchronous API resource
downloading using Python asyncio and aiohttp.

It fetches multiple API resources concurrently while
handling errors, timeouts, and unsafe URLs.

## Features
- Asynchronous API requests
- Concurrent downloads
- Semaphore-based concurrency control
- Request timeout handling
- URL security validation
- JSON download reports
- Automated pytest tests

## Technologies
- Python
- asyncio
- aiohttp
- pytest
- python-dotenv

## Installation

pip install -r requirements.txt

## Run

python main.py

## Test

python -m pytest -v

## Report
Download results are saved in:

reports/download_report.json