from odoo import models, fields, api, _
from odoo.exceptions import UserError

class SaleReport(models.AbstractModel):
    _name = 'report.od_sale_custom.template_report_sale_order'

    @api.model
    def _get_report_values(self, docids, data=None):
        print('self=============>', self)
        print('docids=============>', docids)
        orders = self.env['sale.order'].browse(docids)

        for order in orders:
            if order.state != 'draft':
                raise UserError(_(f"Sale Order {order.name} must be in Draft state to print this report."))

        return {
            'doc_ids': docids,
            'doc_model': 'sale.order',
            'docs': orders,
        }
