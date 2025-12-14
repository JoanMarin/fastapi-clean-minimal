# Copyright 2025 Joan Marín <Github@JoanMarin>
# License AGPL-3.0 or later (https://www.gnu.org/licenses/agpl-3.0).

from odoo import models, fields, api
from odoo.exceptions import ValidationError


class SaleOrder(models.Model):
    _inherit = "sale.order"

    x_order_number = fields.Integer(string="Order Number")
    x_external_company = fields.Selection(
        selection=[
            ("ecommerce", "E-commerce"),
            ("manual", "Manual"),
            ("amazon", "Amazon"),
        ],
        string="External Company",
    )
    x_is_big_order = fields.Boolean(
        string="Is Big Order", compute="_compute_x_is_big_order", store=True
    )

    @api.depends("amount_total")
    def _compute_x_is_big_order(self):
        for rec in self:
            rec.x_is_big_order = rec.amount_total > 500

    @api.constrains("x_order_number")
    def _check_x_order_number(self):
        for rec in self:
            if rec.x_order_number and rec.x_order_number < 10:
                raise ValidationError("x_order_number must be >= 10")
