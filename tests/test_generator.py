"""Tests for invoice-pdf-generator."""
from invoice_pdf_generator.generator import Invoice, LineItem, generate_html


class TestInvoice:
    def test_subtotal_calculation(self):
        invoice = Invoice(
            invoice_number="INV-001",
            client_name="Test Client",
            line_items=[
                LineItem(description="Widget", quantity=2, unit_price=50.0),
                LineItem(description="Gadget", quantity=1, unit_price=100.0),
            ],
        )
        assert invoice.subtotal == 200.0

    def test_tax_calculation(self):
        invoice = Invoice(
            invoice_number="INV-002",
            client_name="Client",
            tax_rate=0.1,
            line_items=[LineItem(description="Service", quantity=1, unit_price=1000.0)],
        )
        assert invoice.tax == 100.0
        assert invoice.total == 1100.0

    def test_html_generation(self):
        invoice = Invoice(
            invoice_number="INV-003",
            client_name="Acme",
            line_items=[LineItem(description="Hosting", quantity=12, unit_price=29.99)],
        )
        html = generate_html(invoice)
        assert "INV-003" in html
        assert "Acme" in html
        assert "359.88" in html

    def test_empty_line_items(self):
        invoice = Invoice(
            invoice_number="INV-004",
            client_name="Empty",
            line_items=[],
        )
        assert invoice.subtotal == 0
        assert invoice.total == 0
        html = generate_html(invoice)
        assert "INV-004" in html

    def test_zero_tax(self):
        invoice = Invoice(
            invoice_number="INV-005",
            client_name="No Tax",
            line_items=[LineItem(description="Item", quantity=1, unit_price=100.0)],
        )
        assert invoice.tax == 0.0
        assert invoice.total == 100.0
