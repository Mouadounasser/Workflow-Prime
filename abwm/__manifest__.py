{
    'name': 'Automated Business Workflow Manager',
    'version': '18.0.1.0.0',
    'summary': 'Manage workflows and automate business processes with flexibility.',
    'description': """
Automated Business Workflow Manager (ABWM)
==========================================
A standalone app to automate internal processes and repetitive tasks.

Features:
- Flexible Rule Builder with Triggers, Conditions, and Actions.
- Task and Request Management system.
- Automation Execution Engine.
- comprehensive Reporting & Dashboard.
    """,
    'category': 'Productivity',
    'author': 'Antigravity',
    'depends': ['base', 'mail', 'web'],
    'data': [
        'security/security.xml',
        'security/ir.model.access.csv',
        'views/task_views.xml',
        'views/rule_views.xml',
        'views/log_views.xml',
        'views/dashboard_views.xml',
        'views/menus.xml',
    ],
    'demo': [],
    'installable': True,
    'application': True,
    'license': 'LGPL-3',
}
