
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


## SQL Investigation Lab

A practical SQLite-based database investigation module
for application support scenarios.

### Features

- Creates a fictional support database.
- Investigates user and course records.
- Identifies duplicate email addresses.
- Identifies duplicate course enrolments.
- Investigates failed login events.
- Groups application errors by HTTP status code.
- Demonstrates INNER JOIN and LEFT JOIN.
- Introduces query execution plans.

### Files

- database_setup.py - Creates the sample database.
- sql_lab.py - Runs interactive SQL investigations.
- support_lab.db - Generated locally; excluded from Git.

### Run the SQL Lab

1. Activate the Python virtual environment.
2. Create the database:

   python database_setup.py

3. Start the investigation tool:

   python sql_lab.py

### Safety

This lab uses fictional data and read-only SQL
investigation queries. It does not connect to any
production database.
