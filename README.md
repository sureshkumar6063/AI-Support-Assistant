
# AI Support Assistant

A local AI-powered L2 application support investigation
assistant built using Python and Ollama.

## Features

- Application log analysis
- Error and warning detection
- Recurring error identification
- Incident classification
- Local knowledge base search
- AI-powered ticket investigation
- Preliminary RCA and customer response drafts
- Timestamped investigation reports

## Technology Stack

- Python
- Ollama
- Llama 3.2 3B
- JSON
- HTTP APIs
- Git and GitHub

## Requirements

- Python 3.x
- Ollama
- Llama 3.2 3B model

## Setup

Download the model:

ollama run llama3.2:3b

Create virtual environment:

py -m venv .venv

Run the ticket assistant:

.\.venv\Scripts\python.exe ticket_assistant.py

Run the log analyser:

.\.venv\Scripts\python.exe log_analyzer.py

## Project Structure

- app.py
- log_analyzer.py
- incident_classifier.py
- knowledge_search.py
- ticket_assistant.py
- knowledge_base.json
- sample_logs.txt
- auth_logs.txt

## Safety

This project uses fictional support tickets and logs.

AI-generated findings are preliminary recommendations.
Human review is required before operational use.
No production commands or database changes are executed.
