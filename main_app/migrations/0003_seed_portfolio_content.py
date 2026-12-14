from datetime import date

from django.db import migrations


def seed_portfolio_content(apps, schema_editor):
    PortfolioProfile = apps.get_model('main_app', 'PortfolioProfile')
    FocusArea = apps.get_model('main_app', 'FocusArea')
    Skill = apps.get_model('main_app', 'Skill')
    Project = apps.get_model('main_app', 'Project')
    ServiceOffer = apps.get_model('main_app', 'ServiceOffer')
    Experience = apps.get_model('main_app', 'Experience')
    BlogArticle = apps.get_model('main_app', 'BlogArticle')

    PortfolioProfile.objects.get_or_create(key='main')

    focus_areas = [
        ('Web applications', 'bi bi-window-stack'),
        ('AI systems', 'bi bi-cpu'),
        ('Backend engineering', 'bi bi-diagram-3'),
    ]
    for sort_order, (label, icon_class) in enumerate(focus_areas):
        FocusArea.objects.get_or_create(
            label=label,
            defaults={'icon_class': icon_class, 'sort_order': sort_order},
        )

    skills = [
        ('Python', 'Py', 'python'),
        ('JavaScript', 'JS', 'js'),
        ('C', 'C', 'c-icon'),
        ('C++', 'C+', 'cpp'),
        ('Django', 'dj', 'django'),
        ('FastAPI', 'ϟ', 'fast'),
        ('Machine Learning', '✥', 'ml'),
        ('Deep Learning', '✺', 'deep'),
        ('HTML5', '5', 'html'),
        ('CSS3', '3', 'css'),
        ('Bootstrap', 'B', 'bs'),
        ('MySQL', '▰', 'sql'),
        ('PostgreSQL', 'P', 'pg'),
        ('Git', '◆', 'git'),
        ('GitHub', '', 'gh'),
        ('Docker', '◉', 'docker'),
    ]
    for sort_order, (name, icon_label, icon_class) in enumerate(skills):
        Skill.objects.get_or_create(
            name=name,
            defaults={
                'icon_label': icon_label,
                'icon_class': icon_class,
                'sort_order': sort_order,
            },
        )

    projects = [
        {
            'title': 'Amar Passport – Multi-Agent AI System',
            'description': 'An intelligent multi-agent system for passport-related guidance and assistance.',
            'technologies': 'Python, Django, AI Agents',
            'visual_style': 'passport',
            'sort_order': 0,
        },
        {
            'title': 'Multi-Tool AI Agent for Bangladesh',
            'description': 'A data-focused AI assistant for answering Bangladesh-specific questions.',
            'technologies': 'Python, LangChain, Django',
            'visual_style': 'agent',
            'sort_order': 1,
        },
        {
            'title': 'Python & Django Based Applications',
            'description': 'Modern web applications built with the Django framework.',
            'technologies': 'Django, JavaScript, Bootstrap',
            'visual_style': 'web',
            'sort_order': 2,
        },
    ]
    for project in projects:
        Project.objects.get_or_create(title=project['title'], defaults=project)

    services = [
        {
            'title': 'Website & Web App Development',
            'summary_title': 'Software Development',
            'description': 'Responsive websites and web applications built around your business needs.',
            'icon_class': 'bi bi-window-stack',
            'price_usd': '$250–$800',
            'price_bdt': '৳30,000–৳96,000',
            'inquiry_message': "Hi, I'd like to order Website & Web App Development.",
            'show_in_summary': True,
            'sort_order': 0,
        },
        {
            'title': 'Django Backend & API Development',
            'summary_title': 'Backend Development',
            'description': 'Backend systems, REST APIs, database integration, and admin tools.',
            'icon_class': 'bi bi-server',
            'price_usd': '$150–$500',
            'price_bdt': '৳18,000–৳60,000',
            'inquiry_message': "Hi, I'd like to order Django Backend & API Development.",
            'show_in_summary': True,
            'sort_order': 1,
        },
        {
            'title': 'AI & Machine Learning Solutions',
            'summary_title': 'AI & ML Solutions',
            'description': 'Practical AI and machine-learning features tailored to your project.',
            'icon_class': 'bi bi-cpu',
            'price_usd': '$300–$1,200',
            'price_bdt': '৳36,000–৳144,000',
            'inquiry_message': "Hi, I'd like to order an AI & Machine Learning Solution.",
            'show_in_summary': True,
            'sort_order': 2,
        },
        {
            'title': 'AI Agent Development',
            'summary_title': 'AI Agent Development',
            'description': 'Task-focused AI agents and assistants integrated with your workflows.',
            'icon_class': 'bi bi-robot',
            'price_usd': '$250–$900',
            'price_bdt': '৳30,000–৳108,000',
            'inquiry_message': "Hi, I'd like to order AI Agent Development.",
            'show_in_summary': True,
            'sort_order': 3,
        },
        {
            'title': 'Bug Fixes & Improvements',
            'description': 'Debugging, feature updates, and usability improvements for existing apps.',
            'icon_class': 'bi bi-bug',
            'price_usd': '$30–$150',
            'price_bdt': '৳3,600–৳18,000',
            'inquiry_message': "Hi, I'd like to order Bug Fixes & Improvements.",
            'sort_order': 4,
        },
        {
            'title': 'Deployment & Technical Support',
            'description': 'Help deploying your application and resolving setup or hosting issues.',
            'icon_class': 'bi bi-tools',
            'price_usd': '$40–$200',
            'price_bdt': '৳4,800–৳24,000',
            'inquiry_message': "Hi, I'd like to order Deployment & Technical Support.",
            'sort_order': 5,
        },
    ]
    for service in services:
        ServiceOffer.objects.get_or_create(title=service['title'], defaults=service)

    Experience.objects.get_or_create(
        title='Technical Expert',
        organization='District Election Office',
        defaults={
            'location': 'Sirajganj',
            'work_type': 'onsite',
            'start_date': date(2025, 2, 2),
            'end_date': date(2025, 4, 10),
            'description': 'Provided technical support related to voter-list update work.',
            'sort_order': 0,
        },
    )

    BlogArticle.objects.get_or_create(
        title='Getting Started with Django',
        defaults={
            'category': 'Technical Article',
            'excerpt': 'A beginner-friendly introduction to the Django web framework.',
            'sort_order': 0,
        },
    )


class Migration(migrations.Migration):

    dependencies = [
        ('main_app', '0002_blogarticle_experience_focusarea_and_more'),
    ]

    operations = [
        migrations.RunPython(seed_portfolio_content, migrations.RunPython.noop),
    ]
