from odoo import api, fields, models, _


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    email_cust = fields.Char(string="Customer Email")

    def _prepare_invoice(self):
        values = super()._prepare_invoice()
        values['email_cust'] = self.email_cust
        return values





class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'

    test_amount = fields.Float(string="Test Amount", default=0.0)

    def _prepare_invoice_line(self, **optional_values):
        res = super()._prepare_invoice_line(**optional_values)
        res.update({
            'test_amount': self.test_amount,
        })
        return res


    def open_sale_order_lines(self):
        self.ensure_one()
        domain = [('product_id.product_tmpl_id', '=', self.product_id.product_tmpl_id.id)]
        return {
            'name': _('Sales history'),
            'type': 'ir.actions.act_window',
            'res_model': 'sale.order.line',
            'domain': domain,
            'context': self.env.context,
            'view_mode': 'list,form',
            'views': [(self.env.ref('od_sale_custom.view_order_line_list2').id, 'list')],
        }


