from odoo import models, fields, api
import logging
_logger = logging.getLogger(__name__)


class ResPartnerCustomerMetrics(models.Model):
    _name = "customer_metrics"


    customer_id = fields.Many2one("res.partner")
    total_sales = fields.Monetary(
        string="Total Sales", compute="_compute_sales_metrics", store=True
    )

    order_count = fields.Integer(
        string="Order Count", compute="_compute_sales_metrics", store=True
    )

    currency_id = fields.Many2one(
        "res.currency", string="Currency",
        default=lambda self: self.env.company.currency_id.id
    )

    @api.depends("customer_id")
    def _compute_sales_metrics(self):
        for rec in self:
            orders = self.env["sale.order"].search([("partner_id", "=", rec.customer_id.id)])
            rec.total_sales = sum(orders.mapped("amount_total"))
            rec.order_count = len(orders)

    def get_top_customers(self):
        records = self.search([], order='total_sales desc', limit=5)
        result = []
        for rec in records:
            result.append({
                'name': rec.customer_id.name,
                'total_sales': rec.total_sales,
                'order_count': rec.order_count,
            })
        _logger.info("Top Customers: %s", result)
        #هنا اول ما تضغط علي الزر في الشاشه هيظهر اعلي 5 عملاء في الشاشه تحت هنا ,,مع تحياتي احمد بهجات
        return True


