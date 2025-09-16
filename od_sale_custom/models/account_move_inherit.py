from odoo import api, fields, models, _


class AccountMove(models.Model):
    _inherit = "account.move"

    email_cust = fields.Char(string="Customer Email")


class AccountMoveLine(models.Model):
    _inherit = 'account.move.line'

    test_amount = fields.Float(string="Test Amount", default=0.0)
