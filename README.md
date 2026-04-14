# Mini Agent System with LangGraph

## Overview
This project is a mini support ticket triage system built with LangGraph and LLMs.

## Features
- Reads support tickets from a CSV file
- Classifies each ticket by department and urgency
- Analyzes each ticket and generates a structured summary
- Saves the results to a JSON file

## Pipeline
1. Load tickets from CSV
2. Classify tickets using LLM
3. Analyze tickets using LLM
4. Save results to JSON

## Technologies
- LangGraph
- LangChain
- OpenAI
- Pydantic
- Python

## Files
- `main.py` — entry point
- `graph.py` — LangGraph pipeline
- `models.py` — Pydantic models
- `prompts.py` — prompts for LLM
- `utils.py` — CSV/JSON helpers
- `sample_tickets.csv` — sample input
- `output.json` — generated output

## How to run
pip install -r requirements.txt
python main.py