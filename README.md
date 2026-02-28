# llm_chess_copilot_sdk

A chess application powered by Large Language Models using the GitHub Copilot SDK.

## Overview

This project integrates LLM capabilities with a chess engine, enabling natural language interaction, move explanation, and AI-driven gameplay analysis via the GitHub Copilot SDK.

## Features

- Chess game logic and board representation
- LLM-powered move suggestions and commentary
- GitHub Copilot SDK integration for AI interactions
- Extensible architecture for additional chess engines

## Project Structure

```
llm_chess_copilot_sdk/
├── src/
│   ├── __init__.py
│   ├── main.py          # Entry point
│   ├── chess_engine.py  # Chess logic
│   └── llm_client.py    # Copilot SDK / LLM integration
├── tests/
│   └── __init__.py
├── requirements.txt
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10+
- A GitHub account with Copilot SDK access

### Installation

```bash
git clone https://github.com/JakobSchweigert/llm_chess_copilot_sdk.git
cd llm_chess_copilot_sdk
python -m venv .venv
.venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

### Run

```bash
python src/main.py
```

## License

MIT
