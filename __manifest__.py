{
    "name": "Custom Sale JSON Field (Text Fallback - Fixed)",
    "version": "1.0",
    "summary": "Adds an editable JSON (as Text) field to Sales Orders (fixed xpath)",
    "description": "This module adds a custom editable Text field for JSON data to the Sales Order form. It is compatible with all Odoo versions and avoids xpath errors by inserting after the Note field.",
    "category": "Sales",
    "author": "Your Name",
    "depends": ["sale"],
    "data": [
        "views/sale_order_view.xml",
        "views/sale_order_line_view.xml"
    ],
    "installable": True,
    "application": False,
    "license": "LGPL-3",
}