from odoo import models, fields, api

class AccountAccount(models.Model):
    _inherit = 'account.account'

    x_last_account_codes = fields.Html(
        string="Last Created Account Codes",
        compute="_compute_last_accounts",
        readonly=True
    )

    @api.depends()
    def _compute_last_accounts(self):
        last_accounts = self.env['account.account'].search(
            [('code', '!=', False)],
            order='code desc',
            limit=10
        )

        html = "<b>Last Created Account Codes:</b><br/>"
        for acc in last_accounts:
            html += "%s - %s<br/>" % (acc.code, acc.name)

        for rec in self:
            rec.x_last_account_codes = html