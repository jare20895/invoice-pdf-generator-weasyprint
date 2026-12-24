"""invoice-pdf-generator — invoice PDF generation from JSON data."""
from invoice_pdf_generator.generator import Invoice, generate_html

__all__ = ["generate_html", "Invoice"]
__version__ = "0.1.0"
