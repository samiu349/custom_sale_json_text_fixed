from odoo import models, fields
class SaleOrderLine(models.Model):


    _inherit = "sale.order.line"

    analytic_distribution = fields.Json(
        string="Analytic Distribution",
        readonly=True
    )
