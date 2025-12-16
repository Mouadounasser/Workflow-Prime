{
    'name': 'Workflow Prime: Business Automation & Rules Engine',
    'version': '18.0.1.0.0',
    'summary': 'Automate internal processes, manage tasks, and streamline workflows with a flexible rules engine.',
    'description': """
Workflow Prime: Business Automation & Rules Engine
==================================================
Transform your Odoo experience with a powerful, standalone automation suite.

Key Features:
-------------
* **Flexible Rule Builder**: visual editor to define triggers (Create, Update, Time-based) and conditions.
* **Task & Request Management**: A dedicated system to track internal requests, tasks, and to-do lists.
* **Automation Execution Engine**: Automatically execute actions like Notifications, Record Updates, and Activity Scheduling.
* **Smart Reporting**: Real-time dashboards to monitor workflow health and team performance.
* **Audit Logging**: Complete transparency with detailed execution logs.

Ideal for:
- Operations Teams needing to standardise processes.
- Managers wanting to automate assignments and alerts.
- Compliance workflow tracking.

No coding required. Fully compatible with Odoo 18.
    """,
    'category': 'Productivity/Workflow',
    'author': 'Antigravity',
    'website': 'https://www.example.com/workflow-prime',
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
    'images': ['static/description/abwm_dashboard_mockup.png'],
    'price': 0.00,
    'currency': 'EUR',
    'installable': True,
    'application': True,
    'license': 'OPL-1',
    'tags': ['automation', 'workflow', 'tasks', 'rules', 'engine', 'productivity', 'process'],
}
