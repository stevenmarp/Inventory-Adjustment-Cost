# -*- coding: utf-8 -*-
from odoo import fields, models


class StockMove(models.Model):
    _inherit = 'stock.move'

    sm_adjustment_cost = fields.Float(copy=False)

    def _get_value_data(
        self,
        forced_std_price=False,
        at_date=False,
        ignore_manual_update=False,
        add_extra_value=True,
    ):
        value_data = super()._get_value_data(
            forced_std_price=forced_std_price,
            at_date=at_date,
            ignore_manual_update=ignore_manual_update,
            add_extra_value=add_extra_value,
        )
        if not self.is_inventory or not self.sm_adjustment_cost:
            return value_data
        quantity = self._get_valued_qty()
        cost = self.sm_adjustment_cost
        return {
            'value': cost * quantity,
            'quantity': quantity,
            'description': self.env._(
                "%(quantity)s %(uom)s at adjustment cost",
                quantity=quantity,
                uom=self.product_id.uom_id.name,
            ),
        }
