Setup:

- Install account_move_line_description
- Install Sales App
- Open Invoicing App
- Goto Customers > Products menu
- Create product "Test Desk" with internal reference "TD01" and without quotation description
- Create product "Test Chair" with internal reference "TC01" and quotation description "Ergonomic"

Check Invoice Line Description:

- Goto Customers > Invoices menu
- Create new invoice with arbitrary customer
- Add a line with product "Test Desk"
- Add a line with product "Test Chair"
- Open Preview of invoice
- Check if description of "Test Desk" is "Test Desk" without "[TD01]"
- Check if description of "Test Chair" is "[TC01] Test Chair" and "Ergonomic"
