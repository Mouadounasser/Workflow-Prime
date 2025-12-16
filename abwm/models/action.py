from odoo import models, fields, api

class ABWMAction(models.Model):
    _name = 'abwm.action'
    _description = 'Automation Action'

    rule_id = fields.Many2one('abwm.rule', string='Rule', required=True, ondelete='cascade')
    action_type = fields.Selection([
        ('notification', 'Send Notification'),
        ('email', 'Send Email'),
        ('update', 'Update Record'),
        ('create_activity', 'Create Activity')
    ], required=True, default='notification')
    
    # For Notification
    notification_message = fields.Char(string='Message')
    
    # For Update
    update_field_id = fields.Many2one('ir.model.fields', string='Field to Update', domain="[('model_id', '=', parent.model_id)]")
    update_value = fields.Char(string='Value')
    
    # For Activity
    activity_type_id = fields.Many2one('mail.activity.type', string='Activity Type')
    activity_summary = fields.Char(string='Summary')
    
    def run_action(self, record):
        if self.action_type == 'notification':
            # Send internal notification (chatter)
            record.message_post(body=self.notification_message or "Automation triggered.")
        
        elif self.action_type == 'update':
            if self.update_field_id and self.update_value:
                # Basic casting, extremely simplified for demo
                # TODO: handle Selection, Many2one etc properly in a real full app
                val = self.update_value
                record.write({self.update_field_id.name: val})
                
        elif self.action_type == 'create_activity':
            if self.activity_type_id:
                record.activity_schedule(
                    self.activity_type_id.id,
                    summary=self.activity_summary or 'Automated Activity'
                )
