from odoo import models, fields, api
class AccountMove(models.Model):
    _inherit = "account.move"

    @api.depends(
        'line_ids.line_total',
    )
    def _compute_amount(self):
        # Call base implementation
        super(AccountMove, self)._compute_amount()

        # Check if custom_total exists in the model
        has_custom_total = "custom_total" in self._fields

        for move in self:
            try:
                # Skip if custom_total exists and has a value > 0 (other module will handle it)
                if has_custom_total and move.custom_total and move.custom_total > 0:
                    continue  

                subtotal = sum(move.line_ids.mapped("line_total")) or 0.0
                total = subtotal or 0.0

                if subtotal <= 0:
                    continue
                # Apply your default logic
                its_untaxed_amount = subtotal * (100.0 / 115.0)
                # its_tax = its_untaxed_amount * tax_rate
                total = round(total, 2)
                its_untaxed_amount = round(its_untaxed_amount, 2)
                its_tax = round(total - its_untaxed_amount, 2)
                
                # move.amount_discount = 0.0
                # move.amount_untaxed = its_untaxed_amount
                # move.amount_tax = its_tax
                # move.amount_total = total
                # move.amount_residual = total
                # move.amount_residual_signed = total
                # print("---39---account_move"*11, move.amount_total, move.amount_untaxed, subtotal)
            except ZeroDivisionError:
                continue
            except Exception as e:
                print(f"Error in custom total computation: {e}")
                continue

    