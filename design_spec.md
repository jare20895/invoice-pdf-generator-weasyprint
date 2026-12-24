# Design Spec: invoice-pdf-generator-weasyprint

## Goal
Build a Python template project that turns a simple invoice JSON or YAML file into a polished PDF invoice using HTML and CSS.

## Target User
- Freelancers
- Small agencies
- Internal ops teams needing branded invoices

## V1 Scope
- Read invoice data from JSON
- Render HTML template
- Produce PDF with WeasyPrint
- Support one clean default invoice theme

## Non-Goals
- No online invoicing app
- No payment processing
- No customer portal
- No invoice database

## Recommended Stack
- Python 3.12+
- WeasyPrint
- Jinja2
- Standard library JSON

## Input Contract
- Seller details
- Buyer details
- Line items
- Tax
- Totals
- Invoice number and due date

## Output
- PDF file
- Optional intermediate HTML for debugging

## Hosting/Cost
- No hosted requirement for v1
- If a demo is needed, host a static sample gallery on Vercel

## Testing Focus
- Template rendering with missing optional fields
- Correct total math
- Stable PDF generation path
- CSS that prints well on standard page sizes
