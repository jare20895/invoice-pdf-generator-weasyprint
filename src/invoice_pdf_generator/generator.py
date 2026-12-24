"""Core: invoice model, HTML template rendering, optional PDF output."""

from __future__ import annotations

from datetime import date
from pathlib import Path

from jinja2 import Template
from pydantic import BaseModel, Field

INVOICE_TEMPLATE = """<!DOCTYPE html>
<html><head><style>
body{font-family:sans-serif;max-width:800px;margin:0 auto;padding:20px}
.header{display:flex;justify-content:space-between;border-bottom:2px solid #333;padding-bottom:10px}
.company{font-size:12px;color:#666}
table{width:100%;border-collapse:collapse;margin:20px 0}
th{background:#333;color:white;padding:8px;text-align:left}
td{padding:8px;border-bottom:1px solid #ddd}
.totals{text-align:right;margin-top:20px}
.total-row{font-size:1.2em;font-weight:bold}
</style></head><body>
<div class="header"><div><h1>INVOICE</h1><p>#{{ invoice_number }}</p></div>
<div class="company">{{ company_name }}<br>{{ company_address }}</div></div>
<div style="display:flex;justify-content:space-between;margin:20px 0">
<div><strong>Bill To:</strong><br>{{ client_name }}<br>{{ client_address }}</div>
<div><strong>Date:</strong> {{ issue_date }}<br><strong>Due:</strong> {{ due_date }}</div></div>
<table><tr><th>Description</th><th>Qty</th><th>Unit Price</th><th>Total</th></tr>
{% for item in line_items %}
<tr><td>{{ item.description }}</td><td>{{ item.quantity }}</td>
<td>${{ "%.2f"|format(item.unit_price) }}</td><td>${{ "%.2f"|format(item.total) }}</td></tr>
{% endfor %}
</table><div class="totals"><p>Subtotal: ${{ "%.2f"|format(subtotal) }}</p>
<p>Tax: ${{ "%.2f"|format(tax) }}</p>
<p class="total-row">Total: ${{ "%.2f"|format(total) }}</p></div></body></html>"""


class LineItem(BaseModel):
    description: str
    quantity: int = 1
    unit_price: float


class Invoice(BaseModel):
    invoice_number: str
    company_name: str = "ACME Corp"
    company_address: str = "123 Main St, Anytown, USA"
    client_name: str
    client_address: str = ""
    issue_date: str = Field(default_factory=lambda: date.today().isoformat())
    due_date: str = Field(default_factory=lambda: date.today().isoformat())
    line_items: list[LineItem]
    tax_rate: float = 0.0
    notes: str = ""

    @property
    def subtotal(self) -> float:
        return sum(item.quantity * item.unit_price for item in self.line_items)

    @property
    def tax(self) -> float:
        return round(self.subtotal * self.tax_rate, 2)

    @property
    def total(self) -> float:
        return round(self.subtotal + self.tax, 2)


def generate_html(invoice: Invoice) -> str:
    template = Template(INVOICE_TEMPLATE)
    return template.render(
        invoice_number=invoice.invoice_number,
        company_name=invoice.company_name,
        company_address=invoice.company_address,
        client_name=invoice.client_name,
        client_address=invoice.client_address,
        issue_date=invoice.issue_date,
        due_date=invoice.due_date,
        line_items=[
        {
            "description": item.description,
            "quantity": item.quantity,
            "unit_price": item.unit_price,
            "total": round(item.quantity * item.unit_price, 2),
        }
        for item in invoice.line_items
    ],
        subtotal=invoice.subtotal,
        tax=invoice.tax,
        total=invoice.total,
    )


def generate_pdf(invoice: Invoice, output_path: Path) -> Path:
    html = generate_html(invoice)
    from weasyprint import HTML
    HTML(string=html).write_pdf(str(output_path))
    return output_path
