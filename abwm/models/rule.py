from odoo import models, fields, api
from odoo.tools.safe_eval import safe_eval

class ABWMRule(models.Model):
    _name = 'abwm.rule'
    _description = 'Automation Rule'

    name = fields.Char(required=True)
    model_id = fields.Many2one('ir.model', string='Model', required=True, ondelete='cascade', domain="[('model', '=', 'abwm.task')]") # Restricted to abwm.task initially for standalone simplicity
    trigger_type = fields.Selection([
        ('create', 'On Creation'),
        ('write', 'On Update'),
        ('time', 'Time Based')
    ], string='Trigger', default='create', required=True)
    
    filter_domain = fields.Char(string='Domain Filter', help="Condition to apply rule")
    
    action_ids = fields.One2many('abwm.action', 'rule_id', string='Actions')
    active = fields.Boolean(default=True)

    def execute_rule(self, record):
        """ Verify condition and execute actions """
        if self.filter_domain:
            domain = safe_eval(self.filter_domain)
            # safe_eval returns a list of domains. We need to check if record satisfies it.
            # Easiest way is to search strictly on this ID.
            if not self.env[self.model_id.model].search_count([('id', '=', record.id)] + domain):
                return False
        
        # Execute actions
        for action in self.action_ids:
            action.run_action(record)
        
        # Log execution
        self.env['abwm.log'].create({
            'rule_id': self.id,
            'res_id': record.id,
            'model': self.model_id.model,
            'message': f"Rule '{self.name}' executed."
        })
