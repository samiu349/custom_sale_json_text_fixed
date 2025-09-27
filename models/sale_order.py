from odoo import models, fields, api


class SaleOrder(models.Model):
    _inherit = "sale.order"

    header_analytic_distribution = fields.Json(
        string="Analytic Distribution",
        help="Analytic distribution applied to all order lines"
    )

    def write(self, vals):
        res = super().write(vals)
        # Jab header analytic distribution change ho to order lines pe propagate karo
        if "header_analytic_distribution" in vals:
            for order in self:
                order.order_line.write({
                    "analytic_distribution": vals["header_analytic_distribution"]
                })
        return res

    analytic_precision = fields.Integer(
        string="Analytic Precision",
        help="Custom field for analytic rounding/precision"
    )
