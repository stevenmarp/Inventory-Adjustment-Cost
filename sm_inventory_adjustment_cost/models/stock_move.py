# -*- coding: utf-8 -*-
from odoo import fields, models


class StockMove(models.Model):
    _inherit = 'stock.move'

    sm_adjustment_cost = fields.Float(copy=False)

    def _get_in_svl_vals(self, forced_quantity):
        if len(self) > 1:
            vals_list = []
            for move in self:
                vals_list += move._get_in_svl_vals(forced_quantity)
            return vals_list
        vals_list = super()._get_in_svl_vals(forced_quantity)
        if not self.is_inventory or not self.sm_adjustment_cost:
            return vals_list
        cost = self.sm_adjustment_cost
        currency = self.company_id.currency_id
        for vals in vals_list:
            value = currency.round(cost * vals.get('quantity', 0.0))
            vals.update({
                'unit_cost': cost,
                'value': value,
            })
            if 'remaining_value' in vals:
                vals['remaining_value'] = value
        return vals_list
