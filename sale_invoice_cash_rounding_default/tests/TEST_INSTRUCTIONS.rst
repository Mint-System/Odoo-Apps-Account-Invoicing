Setup:

- Install sale_invoice_cash_rounding_default

Set Rounding Default:

- Go to Settings > Invoicing
- Go to section "Customer Invoices"
- Enable "Cash Rounding"
- Click "Cash Roundings" and create new cash rounding method, e.g. "0.05 CHF" with precision 0.05 and method "Half-Up"
- Choose this method as "Default Cash Rounding Method" and save

Regular invoice:

- Create a sale order with a product priced 10.02 and confirm it
- Click "Create Invoice", choose "Regular invoice" and create the draft invoice
- On tab "Other Info" check that "Cash Rounding Method" is "0.05 CHF"
- Check that the total is rounded to 0.05

Down payment invoice:

- Create and confirm another sale order
- Click "Create Invoice", choose "Down payment (percentage)" with 33% and create the draft invoice
- Check that "Cash Rounding Method" is "0.05 CHF" and the total is rounded to 0.05

No default:

- Remove the "Default Cash Rounding Method" in the settings
- Create a new invoice from a sale order and check that "Cash Rounding Method" is empty
