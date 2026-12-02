import logging

from odoo import api, models

_logger = logging.getLogger(__name__)


class AccountMoveLine(models.Model):
    _inherit = "account.move.line"

    @api.depends("product_id")
    def _compute_name(self):
        """Use product name without reference if product has no description."""
        res = super()._compute_name()
        for line in self.filtered(
            lambda l: l.product_id
            and l.display_type == "product"
            and l.journal_id.type in ("sale", "purchase")
            and l.move_id.inalterable_hash is False
        ):
            product = line.product_id.with_context(
                lang=line.move_id.partner_id.lang or line.partner_id.lang
            )
            if not product.description_sale and not product.description_purchase:
                line.name = product.name
        return res
