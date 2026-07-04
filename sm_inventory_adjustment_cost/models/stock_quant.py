# -*- coding: utf-8 -*-
from odoo import _, api, fields, models
from odoo.exceptions import ValidationError
from odoo.tools import float_compare


class StockQuant(models.Model):
    _inherit = 'stock.quant'

    adjustment_cost = fields.Float(
        string='Adjustment Unit Cost',
        help="Value the resulting stock move at this unit cost instead of the "
             "product's current cost. Leave at 0 to use the standard behavior.",
    )
    adjustment_reference = fields.Char(
        string='Adjustment Reference',
        help="Free-text reference (e.g. an old PO or audit note) carried onto "
             "the stock move created for this adjustment.",
    )

    @api.model
    def _get_inventory_fields_write(self):
        fields_list = super()._get_inventory_fields_write()
        return fields_list + ['adjustment_cost', 'adjustment_reference']

    def action_apply_inventory(self, date=None):
        for quant in self:
            if quant.adjustment_cost < 0:
                raise ValidationError(_("Adjustment unit cost cannot be negative."))
            if quant.adjustment_cost and float_compare(
                quant.inventory_diff_quantity,
                0,
                precision_rounding=quant.product_uom_id.rounding,
            ) < 0:
                raise ValidationError(_(
                    "Adjustment unit cost can only be used when the counted quantity increases stock. "
                    "Stock decreases use the existing stock valuation cost."
                ))
        result = super().action_apply_inventory(date=date)
        if not result:
            self.exists().write({
                'adjustment_cost': 0.0,
                'adjustment_reference': False,
            })
        return result

    def _get_inventory_move_values(self, qty, location_id, location_dest_id, package_id=False, package_dest_id=False):
        vals = super()._get_inventory_move_values(
            qty, location_id, location_dest_id, package_id=package_id, package_dest_id=package_dest_id)
        if self.adjustment_cost:
            vals['price_unit'] = self.adjustment_cost
            vals['sm_adjustment_cost'] = self.adjustment_cost
        if self.adjustment_reference:
            move_fields = self.env['stock.move']._fields
            if 'name' in move_fields:
                vals['name'] = self.adjustment_reference
            if 'inventory_name' in move_fields:
                vals['inventory_name'] = self.adjustment_reference
            if 'origin' in move_fields:
                vals['origin'] = self.adjustment_reference
        return vals
