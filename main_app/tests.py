from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.test import Client, TestCase

from .models import ContactMessage, Experience, PaymentOption, PortfolioProfile, Project, Skill


class HomePageTests(TestCase):
    def test_homepage_renders_from_split_templates(self):
        response = self.client.get('/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'id="home"')
        self.assertContains(response, 'class="about-section section-wrap" id="about"')
        self.assertContains(response, 'class="skills-section section-wrap" id="skills"')
        self.assertContains(response, 'id="projects"')
        self.assertContains(response, 'class="blog-section section-wrap" id="blog"')
        self.assertContains(response, 'id="contact"')
        self.assertContains(response, 'static/css/style.css')
        self.assertContains(response, 'static/js/main.js')
        self.assertContains(response, 'action="/contact/submit/"')
        self.assertContains(response, 'name="csrfmiddlewaretoken"')
        self.assertContains(response, 'Amar Passport')
        self.assertContains(response, 'Python')
        self.assertContains(response, 'images/payments/bkash.svg')
        self.assertContains(response, 'alt="bKash"')
        self.assertNotContains(response, '{% include')

    def test_homepage_uses_active_payment_options(self):
        payment_option = PaymentOption.objects.get(name='bKash')
        payment_option.is_active = False
        payment_option.save()

        response = self.client.get('/')

        self.assertNotContains(response, 'alt="bKash"')
        self.assertContains(response, 'alt="Nagad"')

    def test_skills_and_experiences_render_as_separate_cards(self):
        Skill.objects.create(name='Portfolio test skill', sort_order=99)
        Experience.objects.create(
            title='Portfolio test role',
            organization='Portfolio test organization',
            start_date='2024-01-01',
            description='A test experience entry.',
        )

        response = self.client.get('/')

        self.assertContains(response, 'class="skill-card"')
        self.assertContains(response, 'Portfolio test skill')
        self.assertContains(response, 'class="experience-section section-wrap" id="experience"')
        self.assertContains(response, 'Portfolio test role')
        self.assertContains(response, 'Portfolio test organization')

    def test_uploaded_payment_logo_replaces_its_static_logo(self):
        payment_option = PaymentOption.objects.get(name='bKash')
        payment_option.image = 'portfolio/payments/custom-bkash.svg'
        payment_option.save()

        response = self.client.get('/')

        self.assertContains(response, 'src="/media/portfolio/payments/custom-bkash.svg"')

    def test_uploaded_skill_logo_replaces_its_text_icon(self):
        skill = Skill.objects.get(name='Python')
        skill.icon_image = 'portfolio/skills/python.png'
        skill.save()

        response = self.client.get('/')

        self.assertContains(response, 'src="/media/portfolio/skills/python.png"')
        self.assertContains(response, 'alt="Python logo"')
        self.assertNotContains(response, '>Py</span>')

    def test_homepage_reflects_admin_content_changes(self):
        profile = PortfolioProfile.objects.get(key='main')
        profile.hero_tagline = 'Updated from the dashboard.'
        profile.save()
        project = Project.objects.get(title__startswith='Amar Passport')
        project.title = 'Updated portfolio project'
        project.save()

        response = self.client.get('/')

        self.assertContains(response, 'Updated from the dashboard.')
        self.assertContains(response, 'Updated portfolio project')

    def test_uploaded_profile_photo_does_not_replace_site_logo(self):
        profile = PortfolioProfile.objects.get(key='main')
        profile.hero_image = 'portfolio/profile/profile-upload.jpg'
        profile.save()

        response = self.client.get('/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'src="/static/images/siam-logo.svg"', count=2)
        self.assertNotContains(response, 'class="brand-logo" src="/media/portfolio/profile/profile-upload.jpg"')

    def test_uploaded_site_logo_replaces_static_logo(self):
        profile = PortfolioProfile.objects.get(key='main')
        profile.logo_image = 'portfolio/branding/uploaded-site-logo.svg'
        profile.save()

        response = self.client.get('/')

        self.assertContains(response, 'src="/media/portfolio/branding/uploaded-site-logo.svg"', count=2)

    def test_uploaded_favicon_replaces_static_favicon(self):
        profile = PortfolioProfile.objects.get(key='main')
        profile.favicon_file = 'portfolio/branding/uploaded-favicon.ico'
        profile.save()

        response = self.client.get('/')

        self.assertContains(response, 'href="/media/portfolio/branding/uploaded-favicon.ico"')
        self.assertNotContains(response, 'href="/static/images/favicon.svg"')


class AdminPanelTests(TestCase):
    def test_admin_login_uses_custom_theme(self):
        response = self.client.get('/admin/login/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'css/admin-theme.css')
        self.assertContains(response, 'Sabbir Ahmed Siam')

    def test_admin_logout_button_is_visible_and_logs_out(self):
        admin_user = get_user_model().objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='test-password',
        )
        self.client.force_login(admin_user)

        dashboard_response = self.client.get('/admin/')

        self.assertContains(dashboard_response, 'id="logout-form"')
        self.assertContains(dashboard_response, 'method="post" action="/admin/logout/"')
        self.assertContains(dashboard_response, 'Log out')

        logout_response = self.client.post('/admin/logout/')
        admin_response = self.client.get('/admin/')

        self.assertEqual(logout_response.status_code, 200)
        self.assertEqual(admin_response.status_code, 302)
        self.assertIn('/admin/login/', admin_response['Location'])

    def test_contact_messages_are_available_in_the_admin(self):
        admin_user = get_user_model().objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='test-password',
        )
        self.client.force_login(admin_user)

        response = self.client.get('/admin/main_app/contactmessage/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'css/admin-theme.css')

    def test_portfolio_projects_are_editable_in_the_admin(self):
        admin_user = get_user_model().objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='test-password',
        )
        self.client.force_login(admin_user)

        response = self.client.get('/admin/main_app/project/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Amar Passport')

    def test_admin_dashboard_shows_custom_overview(self):
        admin_user = get_user_model().objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='test-password',
        )
        self.client.force_login(admin_user)

        response = self.client.get('/admin/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'SABBIR AHMED SIAM')
        self.assertNotContains(response, 'Dashboard navigation')
        self.assertContains(response, 'Manage your website')
        self.assertContains(response, 'Site identity')
        self.assertContains(response, 'Contact messages')
        self.assertContains(response, 'Gallery images')
        self.assertContains(response, 'Payment options')
        self.assertContains(response, 'Focus areas')
        self.assertContains(response, 'Show all administration tools')

    def test_profile_admin_explains_logo_and_profile_photo_fields(self):
        admin_user = get_user_model().objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='test-password',
        )
        self.client.force_login(admin_user)

        response = self.client.get('/admin/main_app/portfolioprofile/main/change/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Only upload here to replace the site logo.')
        self.assertContains(response, 'This does not change the site logo.')

    def test_payment_options_are_available_in_admin(self):
        admin_user = get_user_model().objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='test-password',
        )
        self.client.force_login(admin_user)

        response = self.client.get('/admin/main_app/paymentoption/')
        add_response = self.client.get('/admin/main_app/paymentoption/add/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'bKash')
        self.assertEqual(add_response.status_code, 200)
        self.assertContains(add_response, 'static_path')

    def test_skill_admin_has_a_logo_upload_field(self):
        admin_user = get_user_model().objects.create_superuser(
            username='admin',
            email='admin@example.com',
            password='test-password',
        )
        self.client.force_login(admin_user)

        response = self.client.get('/admin/main_app/skill/add/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'name="icon_image"')
        self.assertContains(response, 'Upload a logo image')


class ContactMessageTests(TestCase):
    def setUp(self):
        cache.clear()

    def test_valid_contact_submission_is_saved(self):
        client = Client(enforce_csrf_checks=True)
        client.get('/')
        csrf_token = client.cookies['csrftoken'].value
        response = client.post('/contact/submit/', {
            'name': 'Siam Visitor',
            'email': 'visitor@example.com',
            'subject': 'Project inquiry',
            'company': '',
            'message': 'I would like to discuss a project.',
            'csrfmiddlewaretoken': csrf_token,
        }, HTTP_ACCEPT='application/json')

        self.assertEqual(response.status_code, 201)
        self.assertEqual(ContactMessage.objects.count(), 1)
        self.assertEqual(ContactMessage.objects.get().email, 'visitor@example.com')

    def test_invalid_contact_submission_is_not_saved(self):
        response = self.client.post('/contact/submit/', {
            'name': 'Siam Visitor',
            'email': 'not-an-email',
            'subject': 'Project inquiry',
            'company': '',
            'message': 'I would like to discuss a project.',
        }, HTTP_ACCEPT='application/json')

        self.assertEqual(response.status_code, 400)
        self.assertEqual(ContactMessage.objects.count(), 0)
