# invoice-pdf-generator

Invoice PDF/HTML generation from JSON data using Jinja2 templates and optional WeasyPrint PDF output.

## Quick Start

```bash
invoice-pdf generate invoice.json -o invoice.html
```

## Input Format

```json
{
  "invoice_number": "INV-001",
  "company_name": "ACME Corp",
  "client_name": "Acme Client",
  "line_items": [
    {"description": "Widget", "quantity": 2, "unit_price": 50.0}
  ],
  "tax_rate": 0.1
}
```

## Features

- JSON → styled HTML invoice (always available)
- `.pdf` output via WeasyPrint (`pip install weasyprint`)
- Automatic subtotal/tax/total calculation
- Pydantic validation of input data
