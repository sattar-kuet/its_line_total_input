from odoo import fields, models, api

class AccountMoveLine(models.Model):
    _inherit = "account.move.line"

    line_total = fields.Float(string="Line Total", digits=(16, 2))
    # Re-define price_unit with higher precision
    price_unit = fields.Float(string='Unit Price', digits=(16, 6), default=0.0)
    
    @api.onchange("line_total")
    def _onchange_line_total(self):
        for line in self:
            qty = line.quantity or 1
            if line.line_total:
                # compute price_unit excluding 15% VAT
                line.price_unit = (line.line_total * 100 / 115) / qty
            else:
                line.price_unit = 0.0
            print("---19---account_move_line"*11, line.line_total)

    @api.onchange("price_unit", "quantity")
    def _onchange_price_unit(self):
        for line in self:
            qty = line.quantity or 1
            if line.price_unit:
                # recompute line_total including 15% VAT
                line.line_total = line.price_unit * qty * 1.15
            else:
                line.line_total = 0.0
            print("---30---account_move_line"*11, line.line_total)

    def create(self, vals_list):
        for vals in vals_list:
            qty = vals.get("quantity", 1)
            if vals.get("price_unit"):
                # compute line_total if price_unit given
                vals["line_total"] = vals["price_unit"] * 1.15 * qty
            elif vals.get("line_total"):
                # compute price_unit if line_total given
                vals["price_unit"] = (vals["line_total"] * 100 / 115) / qty
        return super().create(vals_list)

    def write(self, vals):
        for line in self:
            qty = vals.get("quantity", line.quantity or 1)
            if "price_unit" in vals:
                # update line_total if price_unit given
                vals["line_total"] = vals["price_unit"] * 1.15 * qty
            elif "line_total" in vals:
                # update price_unit if line_total given
                vals["price_unit"] = (vals["line_total"] * 100 / 115) / qty
        return super().write(vals)
