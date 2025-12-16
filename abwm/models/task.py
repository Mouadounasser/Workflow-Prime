from odoo import models, fields, api


class ABWMTask(models.Model):
    _name = 'abwm.task'
    _description = 'Business Task / Request'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Title', required=True, tracking=True)
    description = fields.Html(string='Description')
    status = fields.Selection([
        ('draft', 'Draft'),
        ('in_progress', 'In Progress'),
        ('done', 'Done'),
        ('cancel', 'Cancelled')
    ], string='Status', default='draft', tracking=True, group_expand='_expand_groups')

    priority = fields.Selection([
        ('0', 'Low'),
        ('1', 'Medium'),
        ('2', 'High'),
        ('3', 'Urgent')
    ], string='Priority', default='1', tracking=True)

    user_id = fields.Many2one('res.users', string='Assigned to', default=lambda self: self.env.user, tracking=True)
    date_deadline = fields.Date(string='Deadline', tracking=True)

    tag_ids = fields.Many2many('res.partner.category',
                               string='Tags')  # Reusing existing implementation or create new if needed. Let's create simple char tags or reuse. Reusing partner tags is weird. Let's make it simple or use a new tag model?
    # To keep it standalone and simple, standard tags logic:
    # Actually, let's just use a simple Char for now or no tags, prompt mentioned "custom fields" generally.
    # Prompt: "custom tasks... description, due dates, attachments".
    # Attachments are handled by mail.thread.

    active = fields.Boolean(default=True)

    @api.model
    def _expand_groups(self, states, domain=None, order=None):
        return ['draft', 'in_progress', 'done', 'cancel']

    @api.model_create_multi
    def create(self, vals_list):
        records = super().create(vals_list)
        for record in records:
            record._check_automation(trigger='create')
        return records

    def write(self, vals):
        res = super().write(vals)
        if res:
            for record in self:
                record._check_automation(trigger='write', vals=vals)
        return res

    def _check_automation(self, trigger, vals=None):
        """ Trigger automation rules for this record """
        # Find active rules for this model and trigger
        rules = self.env['abwm.rule'].search([
            ('model_id.model', '=', self._name),
            ('active', '=', True),
            ('trigger_type', '=', trigger)
        ])
        for rule in rules:
            rule.execute_rule(self)
