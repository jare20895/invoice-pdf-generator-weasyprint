# Validation: invoice-pdf-generator-weasyprint

**5 tests passed, 0 failed.** Lint: `All checks passed!`

## Evidence

| Test | Assertion | Result |
|------|-----------|--------|
| test_subtotal_calculation | 2×$50 + 1×$100 = $200 | 200.0 ✓ |
| test_tax_calculation | $1000 × 10% tax = $100, total $1100 | $100 / $1100 ✓ |
| test_html_generation | Invoice number + client name in output | INV-003, Acme ✓ |
| test_empty_line_items | Subtotal/total → 0, HTML still renders | 0.0 / 0.0 ✓ |
| test_zero_tax | tax=0, total=subtotal | $100 ✓ |
