# LightTaxes

A lightweight Python prototype for computing parts of **IRS Form 1040 (2024)** using a hybrid approach:

- **LLM planning** to decide execution order of lines
- **Deterministic engines** for actual tax math
- **Agent-based mapping** from raw input fields to form line keys

## What It Does

The app reads structured tax input, builds a calculation context (`ctx`), and computes derived Form 1040 lines.

Current supported derived lines:

- `line9`
- `line11`
- `line14`
- `line15`
- `line16`

## High-Level Flow

1. Load input JSON from `data/input.json`.
2. Ask Gemini to return an execution plan (array of line IDs).
3. Initialize PDF-based engines:
   - Standard deduction extraction from IRS instructions PDF
   - Tax lookup from generated JSON tax table
4. Run agents to populate base form lines in context.
5. Execute deterministic line computations in dependency order.
6. Print final computed context as JSON.

## Project Structure

- `main.py`: Entry point and orchestration
- `agents/`
  - `form1040Agent.py`: Maps core 1040 inputs to line fields
  - `schedule1Agent.py`: Maps additional income/adjustments
  - `scheduleBAgent.py`: Maps interest/dividend values
- `engine/`
  - `executor.py`: Resolves and computes derived line dependencies
  - `calculationRegistory.py`: Formula registry for supported lines
  - `standardDeductionEngine.py`: Parses deduction values from IRS instructions PDF text
  - `taxTableEngine.py`: Loads bracket table from `data/2024_tax_table_single.json`
  - `pdfNavigator.py`: PDF text extraction helper (PyMuPDF)
- `llm/`
  - `planner.py`: Prompts LLM and validates returned execution order
  - `geminiLLM.py`: Gemini SDK wrapper
  - `baseLLM.py`: LLM interface
- `config/`
  - `settings.py`: model + IRS PDF path settings
  - `apiKey.py`: loads `GEMINI_API_KEY` from `.env`
- `data/`
  - `input.json`: sample input payload
  - `2024_tax_table_single.json`: generated lookup table for single filer
- `generate_tax_table.py`: utility to regenerate tax table JSON

## Requirements

- Python 3.10+
- A Gemini API key
- Dependencies:
  - `google-genai`
  - `python-dotenv`
  - `pymupdf`

Install:

```bash
pip install google-genai python-dotenv pymupdf
```

## Configuration

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_api_key_here
```

Review `config/settings.py`:

- `GEMINI_MODEL` (default: `gemini-2.5-flash`)
- `IRS_INSTRUCTIONS_PATH` (default: `irs_docs/i1040gi--2024.pdf`)

## Running

```bash
python main.py
```

Expected output: final `ctx` JSON printed to stdout with computed lines.

## Input Example

`data/input.json`:

```json
{
  "wages": 60000,
  "taxable_interest": 500,
  "ordinary_dividends": 1000,
  "additional_income": 2000,
  "adjustments": 3000,
  "standard_deduction": 14600
}
```

## Tax Table Utility

To regenerate `data/2024_tax_table_single.json`:

```bash
python generate_tax_table.py
```

## Notes and Current Limitations

- `taxTableEngine.py` currently reads only `data/2024_tax_table_single.json`; filing status is accepted but not yet used to switch table files.
- `main.py` checks for Schedule 1 using `line.startswith("schedule1_")` on planner output. Since planner currently returns line IDs, Schedule 1 may be skipped unless that logic is adjusted.
- Planner output must be valid JSON array; malformed LLM output will fail fast by design.
- This is a prototype and does not cover full IRS form rules.

## Troubleshooting

### `ImportError: cannot import name 'genai' from 'google'`
Install the Gemini SDK:

```bash
pip install google-genai
```

### `ModuleNotFoundError: No module named 'dotenv'`
Install dotenv:

```bash
pip install python-dotenv
```

### `ModuleNotFoundError: No module named 'fitz'`
Install PyMuPDF:

```bash
pip install pymupdf
```

### API key issues

- Ensure `.env` exists in project root.
- Ensure `GEMINI_API_KEY` is set and valid.
