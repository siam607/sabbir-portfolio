from django.contrib import admin

from .models import (
    BlogArticle,
    ContactMessage,
    Experience,
    FocusArea,
    PaymentOption,
    PortfolioGalleryImage,
    PortfolioProfile,
    Project,
    ServiceOffer,
    Skill,
)


@admin.register(PortfolioProfile)
class PortfolioProfileAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Site identity and SEO', {
            'fields': (
                'full_name',
                'professional_title',
                'browser_title',
                'seo_description',
                ('logo_image', 'logo_static_path'),
                ('favicon_file', 'favicon_static_path'),
            ),
            'description': 'The uploaded logo and favicon are separate from your profile photo. Leave them empty to keep the current site logo or favicon.',
        }),
        ('Home section', {
            'fields': (
                'hero_greeting',
                ('hero_name', 'hero_highlight'),
                ('hero_role_prefix', 'hero_default_role'),
                'hero_roles',
                'hero_tagline',
                'hero_description',
                ('hero_image', 'hero_image_static_path', 'hero_image_alt'),
                ('cv_file', 'cv_static_path'),
            ),
        }),
        ('About section', {
            'fields': (
                ('about_heading', 'about_highlight'),
                'about_description',
                ('about_image', 'about_image_static_path', 'about_image_alt'),
                'about_image_caption',
            ),
        }),
        ('Section headings', {
            'fields': (
                ('projects_heading', 'projects_subheading'),
                ('services_heading', 'services_subheading'),
                ('services_summary_heading', 'services_summary_subheading'),
                'pricing_note',
                'experience_heading',
                ('blog_heading', 'blog_subheading'),
                ('contact_form_heading', 'contact_form_subheading'),
                'contact_form_note',
                'contact_details_heading',
            ),
        }),
        ('Contact and social links', {
            'fields': (
                'email',
                'phone',
                'phone_link',
                'whatsapp_number',
                'github_username',
                'github_url',
                'linkedin_url',
            ),
        }),
        ('Footer', {
            'fields': ('footer_availability', 'footer_heading', 'footer_button'),
        }),
    )

    def has_add_permission(self, request):
        return not PortfolioProfile.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def formfield_for_dbfield(self, db_field, request, **kwargs):
        if db_field.name == 'logo_image':
            kwargs['help_text'] = (
                'Only upload here to replace the site logo. '
                'For your personal photo, use Home section → Hero image.'
            )
        elif db_field.name == 'favicon_file':
            kwargs['help_text'] = (
                'Upload an ICO, PNG, or SVG favicon. '
                'Leave empty to keep the existing static favicon.'
            )
        elif db_field.name == 'hero_image':
            kwargs['help_text'] = 'Your homepage profile photo. This does not change the site logo.'
        return super().formfield_for_dbfield(db_field, request, **kwargs)


@admin.register(FocusArea)
class FocusAreaAdmin(admin.ModelAdmin):
    list_display = ('label', 'icon_class', 'sort_order', 'is_published')
    list_editable = ('sort_order', 'is_published')
    ordering = ('sort_order',)


@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon_image', 'icon_label', 'icon_class', 'sort_order', 'is_published')
    list_editable = ('sort_order', 'is_published')
    search_fields = ('name',)
    ordering = ('sort_order',)


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'visual_style', 'sort_order', 'is_published')
    list_editable = ('sort_order', 'is_published')
    list_filter = ('is_published', 'visual_style')
    search_fields = ('title', 'description', 'technologies')
    ordering = ('sort_order',)
    fieldsets = (
        (None, {
            'fields': ('title', 'description', 'technologies'),
        }),
        ('Links and image', {
            'fields': ('details_url', 'github_url', ('image', 'image_alt')),
        }),
        ('Display', {
            'fields': ('visual_style', 'sort_order', 'is_published'),
        }),
    )


@admin.register(ServiceOffer)
class ServiceOfferAdmin(admin.ModelAdmin):
    list_display = ('title', 'price_usd', 'show_in_summary', 'sort_order', 'is_published')
    list_editable = ('show_in_summary', 'sort_order', 'is_published')
    list_filter = ('is_published', 'show_in_summary')
    search_fields = ('title', 'description')
    ordering = ('sort_order',)


@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('title', 'organization', 'start_date', 'end_date', 'sort_order', 'is_published')
    list_editable = ('sort_order', 'is_published')
    list_filter = ('work_type', 'is_published')
    search_fields = ('title', 'organization', 'location', 'description')
    ordering = ('-start_date',)


@admin.register(BlogArticle)
class BlogArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'published_at', 'sort_order', 'is_published')
    list_editable = ('sort_order', 'is_published')
    list_filter = ('category', 'is_published')
    search_fields = ('title', 'category', 'excerpt')
    ordering = ('-published_at', 'sort_order')


@admin.register(PortfolioGalleryImage)
class PortfolioGalleryImageAdmin(admin.ModelAdmin):
    list_display = ('caption', 'image', 'sort_order', 'is_published')
    list_editable = ('sort_order', 'is_published')
    search_fields = ('caption', 'image_alt')
    ordering = ('sort_order',)


@admin.register(PaymentOption)
class PaymentOptionAdmin(admin.ModelAdmin):
    list_display = ('name', 'image', 'static_path', 'sort_order', 'is_active')
    list_editable = ('sort_order', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('name',)
    ordering = ('sort_order',)
    fieldsets = (
        ('Payment option', {
            'fields': ('name', 'image', 'static_path'),
            'description': 'Upload a logo image or use an existing static image path.',
        }),
        ('Display', {
            'fields': ('sort_order', 'is_active'),
        }),
    )


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'email', 'subject', 'message')
    readonly_fields = ('name', 'email', 'subject', 'company', 'message', 'created_at')
    date_hierarchy = 'created_at'
    ordering = ('-created_at',)
    list_per_page = 25

    def has_add_permission(self, request):
        return False


admin.site.site_header = 'Sabbir Ahmed Siam'
admin.site.site_title = 'Sabbir Ahmed Siam'
admin.site.index_title = 'Website management'
admin.site.index_template = 'admin/dashboard.html'
