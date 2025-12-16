from odoo import models, fields

class ABWMLog(models.Model):
    _name = 'abwm.log'
    _description = 'Automation Log'
    _order = 'create_date desc'

    rule_id = fields.Many2one('abwm.rule', string='Rule')
    res_id = fields.Integer(string='Resource ID')
    model = fields.Char(string='Model')
    message = fields.Text(string='Log Message')
