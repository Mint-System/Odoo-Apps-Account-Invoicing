import logging

from odoo import models

_logger = logging.getLogger(__name__)


class SaleOrder(models.Model):
    _inherit = "sale.order"

    def _prepare_invoice(self):
        vals = super()._prepare_invoice()
        if self.company_id.invoice_cash_rounding_id:
            vals["invoice_cash_rounding_id"] = self.company_id.invoice_cash_rounding_id.id
        return vals
