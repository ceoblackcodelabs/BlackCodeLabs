from django.contrib import admin
from django.utils.html import format_html
from .models import (
    TechServices, DataCounter,
    ClientReview, ContactInquiry, Solution,
    PricingPlan, PricingFeature, PricingFAQ,
    PortfolioProject,
)
from django.utils import timezone
from django.utils.safestring import mark_safe

@admin.register(TechServices)
class TechServicesAdmin(admin.ModelAdmin):
    list_display = ('name', 'icon_preview', 'created_at', 'updated_at')
    list_filter = ('created_at', 'updated_at')
    search_fields = ('name', 'description')
    readonly_fields = ('created_at', 'updated_at', 'icon_preview_detailed')
    fieldsets = (
        ('Service Information', {
            'fields': ('name', 'description')
        }),
        ('Icon Settings', {
            'fields': ('icon', 'icon_preview_detailed'),
            'description': 'Paste HTML/icon code here (Font Awesome, SVG, etc.)'
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def icon_preview(self, obj):
        if obj.icon:
            return mark_safe(f'<div style="font-size: 20px;">{obj.icon}</div>')
        return "No Icon"
    icon_preview.short_description = 'Icon'

    def icon_preview_detailed(self, obj):
        if obj.icon:
            return mark_safe(f'''
                <div style="margin: 10px 0;">
                    <div style="font-size: 30px; margin-bottom: 10px;">{obj.icon}</div>
                    <div style="background: #f5f5f5; padding: 10px; border-radius: 5px;">
                        <code>{obj.icon}</code>
                    </div>
                </div>
            ''')
        return "No Icon"
    icon_preview_detailed.short_description = 'Icon Preview'

@admin.register(DataCounter)
class DataCounterAdmin(admin.ModelAdmin):
    list_display = ('is_active', 'projects_delivered', 'systems_automated',
                    'happy_clients', 'returning_clients', 'updated_at')
    list_editable = ('projects_delivered', 'systems_automated', 'happy_clients', 'returning_clients')
    list_filter = ('is_active', 'updated_at')
    readonly_fields = ('updated_at',)
    actions = ['activate_counters', 'deactivate_counters']

    def activate_counters(self, request, queryset):
        queryset.update(is_active=True)
        self.message_user(request, f'{queryset.count()} counter(s) activated.')
    activate_counters.short_description = "Activate selected counters"

    def deactivate_counters(self, request, queryset):
        queryset.update(is_active=False)
        self.message_user(request, f'{queryset.count()} counter(s) deactivated.')
    deactivate_counters.short_description = "Deactivate selected counters"

@admin.register(ClientReview)
class ClientReviewAdmin(admin.ModelAdmin):
    list_display = ('image_preview', 'client_name', 'client_position',
                    'rating_stars', 'is_featured', 'created_at')
    list_display_links = ('image_preview', 'client_name')
    list_editable = ('is_featured', 'client_position')
    list_filter = ('is_featured', 'rating', 'created_at')
    search_fields = ('client_name', 'client_position', 'review_text')
    readonly_fields = ('created_at', 'image_preview_large')
    fieldsets = (
        ('Client Information', {
            'fields': ('client_name', 'client_position', 'client_company')
        }),
        ('Review Content', {
            'fields': ('review_text', 'rating')
        }),
        ('Profile Picture', {
            'fields': ('client_picture', 'image_preview_large'),
            'description': 'Upload a professional profile picture'
        }),
        ('Display Settings', {
            'fields': ('is_featured', 'display_order')
        }),
        ('Metadata', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )

    def rating_stars(self, obj):
        return format_html(
            '<span style="color: #ffc107; font-size: 14px;">{}</span>',
            obj.stars_display()
        )
    rating_stars.short_description = 'Rating'

    def image_preview(self, obj):
        if obj.client_picture:
            return format_html(
                '<img src="{}" width="40" height="40" style="border-radius: 50%; object-fit: cover;" />',
                obj.client_picture.url
            )
        return "No Image"
    image_preview.short_description = 'Client'

    def image_preview_large(self, obj):
        if obj.client_picture:
            return format_html(
                '<img src="{}" width="150" height="150" style="border-radius: 50%; object-fit: cover; border: 3px solid #eee;" />',
                obj.client_picture.url
            )
        return "No Image"
    image_preview_large.short_description = 'Current Photo'

# Customize admin site
admin.site.site_header = "Company Dashboard"
admin.site.site_title = "Company Admin"
admin.site.index_title = "Welcome to Company Administration"


@admin.register(ContactInquiry)
class ContactInquiryAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'subject', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('first_name', 'last_name', 'email', 'subject', 'message')
    readonly_fields = ('created_at', 'updated_at', 'ip_address', 'user_agent', 'referrer')

    fieldsets = (
        ('Contact Information', {
            'fields': ('first_name', 'last_name', 'email', 'phone', 'company')
        }),
        ('Inquiry Details', {
            'fields': ('subject', 'message', 'newsletter_subscribed')
        }),
        ('Status', {
            'fields': ('status', 'priority')
        }),
        ('Technical Information', {
            'fields': ('ip_address', 'user_agent', 'referrer'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def full_name(self, obj):
        return f"{obj.first_name} {obj.last_name}"
    full_name.short_description = 'Name'

    # Simple actions without complex HTML
    actions = ['mark_as_new', 'mark_as_responded', 'mark_as_closed']

    def mark_as_new(self, request, queryset):
        updated = queryset.update(status='new')
        self.message_user(request, f'{updated} inquiries marked as new.')
    mark_as_new.short_description = "Mark as New"

    def mark_as_responded(self, request, queryset):
        updated = queryset.update(status='responded')
        self.message_user(request, f'{updated} inquiries marked as responded.')
    mark_as_responded.short_description = "Mark as Responded"

    def mark_as_closed(self, request, queryset):
        updated = queryset.update(status='closed')
        self.message_user(request, f'{updated} inquiries marked as closed.')
    mark_as_closed.short_description = "Mark as Closed"


@admin.register(Solution)
class SolutionAdmin(admin.ModelAdmin):
    list_display = ('title', 'display_order', 'is_active', 'icon_preview', 'created_at')
    list_filter = ('is_active', 'icon_class', 'created_at')
    search_fields = ('title', 'short_description', 'detailed_description')
    list_editable = ('display_order', 'is_active')
    readonly_fields = ('slug', 'created_at', 'updated_at')
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'short_description', 'detailed_description')
        }),
        ('Visual Elements', {
            'fields': ('icon_class', 'z_index')
        }),
        ('Content', {
            'fields': ('features', 'cta_text', 'cta_link')
        }),
        ('Display Settings', {
            'fields': ('display_order', 'is_active')
        }),
        ('Metadata', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )

    def icon_preview(self, obj):
        return format_html('<i class="fas {}"></i> {}', obj.icon_class, obj.get_icon_class_display())
    icon_preview.short_description = 'Icon'

    def get_queryset(self, request):
        return super().get_queryset(request).order_by('display_order', 'title')



# ---------------------------------------------------------------------------
# PRICING
# ---------------------------------------------------------------------------
class PricingFeatureInline(admin.TabularInline):
    model = PricingFeature
    extra = 1


@admin.register(PricingPlan)
class PricingPlanAdmin(admin.ModelAdmin):
    list_display = ('name', 'project_price', 'maintenance_monthly', 'is_featured', 'is_active', 'display_order')
    list_editable = ('is_featured', 'is_active', 'display_order')
    prepopulated_fields = {'slug': ('name',)}
    inlines = [PricingFeatureInline]


@admin.register(PricingFAQ)
class PricingFAQAdmin(admin.ModelAdmin):
    list_display = ('question', 'display_order', 'is_active')
    list_editable = ('display_order', 'is_active')


# ---------------------------------------------------------------------------
# PORTFOLIO
# ---------------------------------------------------------------------------
@admin.register(PortfolioProject)
class PortfolioProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'client_name', 'completed_year', 'is_featured', 'is_active', 'display_order')
    list_editable = ('is_featured', 'is_active', 'display_order')
    list_filter = ('category', 'is_active', 'is_featured')
    search_fields = ('title', 'client_name', 'summary')
    prepopulated_fields = {'slug': ('title',)}



from .models import FunnelLead  # noqa: E402


@admin.register(FunnelLead)
class FunnelLeadAdmin(admin.ModelAdmin):
    list_display = ("name", "company", "niche", "service", "phone", "status", "created_at")
    list_filter = ("niche", "service", "status", "created_at")
    list_editable = ("status",)
    search_fields = ("name", "company", "phone", "goal")
    readonly_fields = ("niche", "service", "name", "company", "goal", "phone", "page", "referrer",
                       "ip_address", "user_agent", "created_at")


from django.shortcuts import redirect  # noqa: E402
from django.urls import reverse  # noqa: E402

from .models import SiteSettings  # noqa: E402


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    """One page for the site's contact details, location, hours and socials. Opens straight on the form."""
    fieldsets = (
        ("Contact", {"fields": ("email", "sales_email", "phone", "whatsapp", "whatsapp_message"),
                     "description": "Used by every Call, WhatsApp and email link on the site, including the blog posts."}),
        ("Socials page", {"fields": ("contact_name", "contact_title", "info_email", "projects_delivered"),
                          "description": "Shown on /socials/ and saved into a visitor's phone by the “Save my contact” button, "
                                         "with the call number and main email above."}),
        ("Location", {"fields": ("location", "street_address", "city", "country_code", "map_url", "remote_note")}),
        ("Business hours", {"fields": ("hours_weekdays", "hours_saturday", "hours_sunday", "hours_timezone",
                                       "response_time")}),
        ("Social media", {"fields": ("x_twitter", "linkedin", "github", "instagram", "youtube", "facebook", "tiktok",
                                     "google_reviews", "google_rating", "google_review_count", "profile_links"),
                          "description": "Leave a box empty to hide that icon. Filled-in profiles appear in the footer "
                                         "and are shared with Google."}),
        ("Footer", {"fields": ("footer_text",)}),
    )
    readonly_fields = ("updated_at",)

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False

    def changelist_view(self, request, extra_context=None):
        obj = SiteSettings.load()
        return redirect(reverse("admin:Home_sitesettings_change", args=[obj.pk]))
