from django.core.exceptions import ValidationError
from django.db import models


class PortfolioProfile(models.Model):
    key = models.CharField(max_length=20, primary_key=True, default='main', editable=False)
    browser_title = models.CharField(max_length=180, default='Md. Sabbir Ahmed Siam | Software Developer & AI/ML Engineer')
    seo_description = models.CharField(
        max_length=255,
        default='Md. Sabbir Ahmed Siam — Software Developer and AI & ML Engineer.',
    )
    full_name = models.CharField(max_length=150, default='Md. Sabbir Ahmed Siam')
    professional_title = models.CharField(
        max_length=180,
        default='Software Developer | AI & ML Engineer',
    )
    logo_image = models.ImageField(upload_to='portfolio/branding/', blank=True)
    logo_static_path = models.CharField(max_length=150, default='images/siam-logo.svg')
    favicon_file = models.FileField(upload_to='portfolio/branding/', blank=True)
    favicon_static_path = models.CharField(max_length=150, default='images/favicon.svg')

    hero_greeting = models.CharField(max_length=100, default="Hello, I'm")
    hero_name = models.CharField(max_length=120, default='Md. Sabbir Ahmed')
    hero_highlight = models.CharField(max_length=80, default='Siam')
    hero_role_prefix = models.CharField(max_length=40, default="I'm a")
    hero_default_role = models.CharField(max_length=80, default='Software Developer')
    hero_roles = models.CharField(
        max_length=600,
        default='AI & ML Engineer|Deep Learning Engineer|Machine Learning Engineer|Python Developer|Data Scientist|AI Researcher|AI Engineer|Deep Learning Researcher|Computer Vision Engineer|NLP Engineer|Web Developer|Software Engineer|Data Analyst|AI Enthusiast',
        help_text='Separate rotating titles with the | character.',
    )
    hero_tagline = models.CharField(
        max_length=180,
        default='Turning Ideas into Intelligent Digital Solutions.',
    )
    hero_description = models.TextField(
        default='I build modern software applications and intelligent AI-powered solutions using Python, Django, Machine Learning, and emerging AI technologies.',
    )
    hero_image = models.ImageField(upload_to='portfolio/profile/', blank=True)
    hero_image_static_path = models.CharField(max_length=150, default='images/siam-profile.jpg')
    hero_image_alt = models.CharField(
        max_length=200,
        default='Md. Sabbir Ahmed Siam at his computer with code on both screens',
    )
    cv_file = models.FileField(upload_to='portfolio/files/', blank=True)
    cv_static_path = models.CharField(max_length=180, default='files/Md. Sabbir Ahmed Siam_CV.pdf')

    about_heading = models.CharField(
        max_length=180,
        default='Crafting Intelligent Solutions with',
    )
    about_highlight = models.CharField(max_length=80, default='Passion')
    about_description = models.TextField(
        default='I am a passionate Software Developer and AI & ML Engineer with a strong foundation in Python, Django, and machine learning. I love building scalable web applications and intelligent systems that solve real-world problems.',
    )
    about_image = models.ImageField(upload_to='portfolio/about/', blank=True)
    about_image_static_path = models.CharField(max_length=180, default='images/developer-workspace.jpg')
    about_image_alt = models.CharField(max_length=200, default='Developer workspace')
    about_image_caption = models.CharField(max_length=100, default='Ideas into code')

    projects_heading = models.CharField(max_length=100, default='Featured Projects')
    projects_subheading = models.CharField(max_length=180, default='Some of my notable projects')
    services_heading = models.CharField(max_length=100, default='Services')
    services_subheading = models.CharField(
        max_length=180,
        default='Choose a service and send an order inquiry directly.',
    )
    services_summary_heading = models.CharField(max_length=100, default='Services')
    services_summary_subheading = models.CharField(max_length=100, default='What I Offer')
    pricing_note = models.CharField(
        max_length=240,
        default='Prices are estimates. BDT amounts use an approximate rate of ৳120 per USD. Final pricing depends on project scope and will be confirmed before work begins.',
    )
    experience_heading = models.CharField(max_length=100, default='Professional Journey')
    blog_heading = models.CharField(max_length=100, default='Blog & Articles')
    blog_subheading = models.CharField(max_length=120, default='Read my latest articles')
    contact_form_heading = models.CharField(max_length=100, default='Contact Me')
    contact_form_subheading = models.CharField(max_length=100, default="Let's work together!")
    contact_form_note = models.CharField(
        max_length=180,
        default='Send me a message about your project.',
    )
    contact_details_heading = models.CharField(max_length=100, default='Get in Touch')

    email = models.EmailField(default='eng.sabbirahmedsiam@gmail.com')
    phone = models.CharField(max_length=40, default='01795371990')
    phone_link = models.CharField(max_length=40, default='+8801795371990')
    whatsapp_number = models.CharField(max_length=24, default='8801795371990')
    github_username = models.CharField(max_length=80, default='siam607')
    github_url = models.URLField(blank=True, default='https://github.com/siam607')
    linkedin_url = models.URLField(
        blank=True,
        default='https://www.linkedin.com/in/md-sabbir-ahmed-siam-722618220/',
    )

    footer_availability = models.CharField(max_length=100, default='Available for work')
    footer_heading = models.CharField(
        max_length=180,
        default='Let’s build your next digital product.',
    )
    footer_button = models.CharField(max_length=60, default='Hire Me')

    class Meta:
        verbose_name = 'Portfolio content'
        verbose_name_plural = 'Portfolio content'

    def __str__(self):
        return self.full_name


class FocusArea(models.Model):
    label = models.CharField(max_length=80)
    icon_class = models.CharField(max_length=80, default='bi bi-stars')
    sort_order = models.PositiveSmallIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ('sort_order', 'pk')

    def __str__(self):
        return self.label


class Skill(models.Model):
    name = models.CharField(max_length=80)
    icon_image = models.ImageField(
        upload_to='portfolio/skills/',
        blank=True,
        help_text='Upload a logo image to use instead of the text or built-in icon.',
    )
    icon_label = models.CharField(max_length=16, blank=True)
    icon_class = models.CharField(max_length=40, default='python')
    sort_order = models.PositiveSmallIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ('sort_order', 'pk')

    def __str__(self):
        return self.name


class Project(models.Model):
    class VisualStyle(models.TextChoices):
        PASSPORT = 'passport', 'Passport system'
        AGENT = 'agent', 'AI agent'
        WEB = 'web', 'Web application'
        ABSTRACT = 'abstract', 'Abstract'

    title = models.CharField(max_length=160)
    description = models.TextField()
    technologies = models.CharField(
        max_length=300,
        blank=True,
        help_text='Separate technologies with commas.',
    )
    details_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    image = models.ImageField(upload_to='portfolio/projects/', blank=True)
    image_alt = models.CharField(max_length=200, blank=True)
    visual_style = models.CharField(
        max_length=20,
        choices=VisualStyle.choices,
        default=VisualStyle.ABSTRACT,
    )
    sort_order = models.PositiveSmallIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ('sort_order', 'pk')

    def __str__(self):
        return self.title

    @property
    def technology_tags(self):
        return [tag.strip() for tag in self.technologies.split(',') if tag.strip()]


class ServiceOffer(models.Model):
    title = models.CharField(max_length=150)
    summary_title = models.CharField(max_length=100, blank=True)
    description = models.TextField()
    icon_class = models.CharField(max_length=80, default='bi bi-stars')
    price_usd = models.CharField(max_length=60, blank=True)
    price_bdt = models.CharField(max_length=80, blank=True)
    inquiry_message = models.CharField(max_length=240, blank=True)
    show_in_summary = models.BooleanField(default=False)
    sort_order = models.PositiveSmallIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ('sort_order', 'pk')

    def __str__(self):
        return self.title


class Experience(models.Model):
    class WorkType(models.TextChoices):
        ONSITE = 'onsite', 'On-site'
        REMOTE = 'remote', 'Remote'
        HYBRID = 'hybrid', 'Hybrid'

    title = models.CharField(max_length=120)
    organization = models.CharField(max_length=150)
    location = models.CharField(max_length=100, blank=True)
    work_type = models.CharField(max_length=12, choices=WorkType.choices, default=WorkType.ONSITE)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    description = models.TextField()
    sort_order = models.PositiveSmallIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ('-start_date', 'sort_order', 'pk')
        verbose_name_plural = 'experience'

    def __str__(self):
        return f'{self.title} at {self.organization}'


class BlogArticle(models.Model):
    title = models.CharField(max_length=180)
    category = models.CharField(max_length=80, default='Article')
    excerpt = models.TextField()
    article_url = models.URLField(blank=True)
    image = models.ImageField(upload_to='portfolio/articles/', blank=True)
    image_alt = models.CharField(max_length=200, blank=True)
    published_at = models.DateField(blank=True, null=True)
    sort_order = models.PositiveSmallIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ('-published_at', 'sort_order', 'pk')
        verbose_name = 'blog article'
        verbose_name_plural = 'blog articles'

    def __str__(self):
        return self.title


class PortfolioGalleryImage(models.Model):
    image = models.ImageField(upload_to='portfolio/gallery/')
    caption = models.CharField(max_length=120, blank=True)
    image_alt = models.CharField(max_length=200, blank=True)
    sort_order = models.PositiveSmallIntegerField(default=0)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ('sort_order', 'pk')
        verbose_name = 'gallery image'
        verbose_name_plural = 'gallery images'

    def __str__(self):
        return self.caption or self.image.name


class PaymentOption(models.Model):
    name = models.CharField(max_length=80)
    image = models.ImageField(upload_to='portfolio/payments/', blank=True)
    static_path = models.CharField(max_length=180, blank=True)
    sort_order = models.PositiveSmallIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ('sort_order', 'pk')
        verbose_name = 'payment option'
        verbose_name_plural = 'payment options'

    def clean(self):
        if not self.image and not self.static_path:
            raise ValidationError({
                'static_path': 'Upload a logo image or enter a static image path.',
            })

    def __str__(self):
        return self.name


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=150)
    company = models.CharField(max_length=150, blank=True)
    message = models.TextField(max_length=5000)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} - {self.subject}'
