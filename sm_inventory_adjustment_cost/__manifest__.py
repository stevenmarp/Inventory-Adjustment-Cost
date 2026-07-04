# -*- coding: utf-8 -*-
{
    'name': 'Inventory Adjustment Cost',
    'version': '18.0.1.0.0',
    'category': 'Inventory/Inventory',
    'summary': 'Set a custom unit cost and reference on inventory adjustments',
    'description': """
Inventory Adjustment Cost
==========================

Standard inventory increases always value the correction at the product's
existing cost. This module lets a stock manager set a different unit cost and
a document reference (e.g. an old PO or audit note) directly on the
adjustment line, so the resulting stock move, valuation layer, and accounting
entry are valued correctly the moment the adjustment is applied.

Main Features
-------------
* Optional unit cost override per inventory increase line.
* Optional reference note carried onto the resulting stock move.
* No manual journal correction needed afterwards - valuation is right the first time.
* Works with the standard Inventory Adjustments editable list, no extra screens.
    """,
    'author': 'Steven Marp',
    'website': 'https://apps.odoo.com/apps/modules/browse?author=Steven Marp',
    'license': 'OPL-1',
    'depends': ['stock_account'],
    'data': [
        'views/stock_quant_views.xml',
    ],
    'images': [
        'static/description/banner.gif',
        'static/description/icon.png',
        'static/description/ss-01-adjustment-columns.png',
        'static/description/ss-02-cost-updated.png',
        'static/description/ss-03-stock-valuation.png',
        'static/description/ss-04-journal-entry.png',
        'static/description/ss-05-negative-adjustment-cost.png',
        'static/description/ss-06-negative-validation.png',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'price': 39.00,
    'currency': 'USD',
}
