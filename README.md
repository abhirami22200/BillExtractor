# ReceiptVision AI

ReceiptVision AI is a Python-based application that extracts structured information from handwritten receipts using Vision LLMs and compares their performance.

## Features

- Extracts:
  - Vendor Name
  - Invoice Number
  - Date
  - Amount
  - Currency
  - GST
- Compares multiple Vision LLMs
- Evaluates extraction accuracy against ground truth
- Supports Zoho Books expense integration

## Project Structure

```
app.py              # Runs extraction
models.py           # Vision model wrappers
prompts.py          # Extraction prompt
evaluator.py        # Accuracy evaluation
zoho.py             # Zoho Books integration
dataset/            # Receipt images
outputs/            # Model outputs
```

## Models

- OpenAI GPT-4.1-mini
- Google Gemini 2.5 Flash

## Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```
OPENAI_API_KEY=your_key
GOOGLE_API_KEY=your_key
ZOHO_ACCESS_TOKEN=your_token
ZOHO_ORGANIZATION_ID=your_org_id
```

## Run

```bash
python app.py
```

Run evaluation:

```bash
python evaluator.py
```

## Recommendation

This project compares the accuracy and cost of different Vision LLMs for handwritten receipt extraction to determine the most suitable model for expense automation.
