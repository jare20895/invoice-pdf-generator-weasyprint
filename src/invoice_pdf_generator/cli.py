"""CLI for invoice-pdf-generator."""
from __future__ import annotations

import json
from pathlib import Path

import typer
from rich.console import Console

from invoice_pdf_generator.generator import Invoice, generate_html, generate_pdf

app = typer.Typer(no_args_is_help=True)
console = Console()

@app.command()
def generate(
    invoice_file: str = typer.Argument(help="JSON invoice data file"),
    output: str = typer.Option("invoice.html", "--output", "-o", help="Output filepath"),
) -> None:
    data = json.loads(Path(invoice_file).read_text())
    invoice = Invoice(**data)
    if output.endswith(".pdf"):
        try:
            path = generate_pdf(invoice, Path(output))
            console.print(f"[green]PDF generated: {path}[/]")
        except ImportError:
            console.print("[red]weasyprint not installed. Install with: pip install weasyprint[/]")
            raise typer.Exit(code=1)
    else:
        html = generate_html(invoice)
        Path(output).write_text(html)
        console.print(f"[green]HTML generated: {output}[/]")
    console.print(f"Total: ${invoice.total:.2f}")

if __name__ == "__main__":
    app()
