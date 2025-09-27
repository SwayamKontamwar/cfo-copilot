# CFO Copilot

An AI-powered Streamlit app for CFOs to ask questions about monthly financials and get instant answers with charts, powered by Python and Plotly.

## Features
- Chat interface for finance questions (e.g., "What was June 2025 revenue vs budget in USD?")
- Board-ready answers and interactive charts
- Supports: Revenue vs Budget, Gross Margin %, Opex breakdown, EBITDA, Cash runway
- Uses sample CSVs in `fixtures/`

## Setup
1. **Clone the repo:**
   ```sh
   git clone <your-repo-url>
   cd <repo-folder>
   ```
2. **Install dependencies:**
   ```sh
   pip install -r requirements.txt
   ```

## Running the App
```sh
streamlit run app.py
```

## Running Tests
```sh
pytest
```

## Example Questions
- What was June 2025 revenue vs budget in USD?
- Show Gross Margin % trend for the last 3 months.
- Break down Opex by category for June 2025.
- What is our cash runway right now?

## File Structure
- `app.py` — Streamlit app
- `agent/` — Agent logic (intent classification, data tools)
- `fixtures/` — Sample CSVs
- `tests/` — Pytest tests

