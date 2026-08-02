PROMPT = """
You are an expert OCR and document information extraction system.

Extract the following fields from this handwritten receipt.

Return ONLY valid JSON.
Do not wrap the JSON in markdown.
Do not include any explanation or extra text.

{
    "vendor": "",
    "invoice_number": "",
    "date": "",
    "amount": "",
    "currency": "",
    "gst": ""
}

Rules:
- If a field is missing, return null.
- Use ISO format (YYYY-MM-DD) if the date is clear.
- Return amount as a number without currency symbols.
- Return currency as "INR" if the receipt is in Indian Rupees.
- Preserve the vendor name exactly as written.
"""