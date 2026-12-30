from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.utils.html import format_html
import PIL
from decimal import Decimal
import uuid
from PIL import Image
from django.utils import timezone
import ipaddress
from django.urls import reverse
from django.core.validators import RegexValidator
import os
from django.utils.text import slugify
from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator
from utils.upload_validators import validate_image_10mb

class TechServices(models.Model):
    id = models.BigAutoField(primary_key=True)
    icon = models.TextField("Icon HTML")
    name = models.CharField(max_length=100)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Order by creation date by default
    class Meta:
        verbose_name = "Tech Service"
        verbose_name_plural = "Tech Services"
        ordering = ['created_at']

    def __str__(self):
        return self.name

class DataCounter(models.Model):
    id = models.BigAutoField(primary_key=True)
    projects_delivered = models.IntegerField("Projects Delivered", default=1000)
    systems_automated = models.IntegerField("Systems Automated", default=1000)
    happy_clients = models.IntegerField("Happy Clients", default=0)
    returning_clients = models.IntegerField("Returning Clients", default=1000)
    is_active = models.BooleanField("Active", default=True,
                                   help_text="Uncheck to hide from website")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Data Counter"
        verbose_name_plural = "Data Counters"

    def __str__(self):
        return f"Counter Stats (Active: {self.is_active})"

def validate_square_image(image):
    """Validate that image is square"""
    img = Image.open(image)
    if img.width != img.height:
        raise ValidationError('Image must be square (same width and height)')

def validate_image_size(image, max_size_mb=2):
    """Validate image file size"""
    filesize = image.size
    if filesize > max_size_mb * 1024 * 1024:
        raise ValidationError(f"Max file size is {max_size_mb}MB")


class ClientReview(models.Model):
    id = models.BigAutoField(primary_key=True)
    client_name = models.CharField(max_length=100)
    client_position = models.CharField(max_length=100)
    client_company = models.CharField(max_length=100, blank=True, null=True)
    client_picture = models.ImageField(
        upload_to='client_pictures/',
        validators=[validate_image_size],
        help_text="Upload a profile picture (recommended: 400x400 pixels)"
    )
    review_text = models.TextField()
    rating = models.PositiveSmallIntegerField(
        choices=[(1, '1 Star'), (2, '2 Stars'), (3, '3 Stars'), (4, '4 Stars'), (5, '5 Stars')],
        default=5
    )
    is_featured = models.BooleanField("Featured Review", default=False)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Client Review"
        verbose_name_plural = "Client Reviews"
        ordering = ['-is_featured', '-display_order', '-created_at']
        indexes = [
            models.Index(fields=['-is_featured', '-display_order', '-created_at']),
        ]

    def save(self, *args, **kwargs):
        # Check if picture exists and is being updated
        if self.pk:
            try:
                old_instance = ClientReview.objects.get(pk=self.pk)
                if old_instance.client_picture != self.client_picture:
                    # Delete old picture if new one is uploaded
                    old_instance.client_picture.delete(save=False)
            except ClientReview.DoesNotExist:
                pass

        super().save(*args, **kwargs)

        if self.client_picture:
            try:
                img = Image.open(self.client_picture.path)

                # Convert if necessary
                if img.mode in ('RGBA', 'LA', 'P'):
                    background = Image.new('RGB', img.size, (255, 255, 255))
                    background.paste(img, mask=img.split()[-1] if img.mode == 'RGBA' else None)
                    img = background

                # Resize to profile picture size (400x400 for web)
                profile_size = 400

                # Resize maintaining aspect ratio
                img.thumbnail((profile_size, profile_size), Image.Resampling.LANCZOS)

                # Create circular mask for profile picture style (optional)
                # Or save as square with rounded corners
                img.save(self.client_picture.path, 'JPEG', quality=85)

            except Exception as e:
                # Log error but don't break the save
                import logging
                logger = logging.getLogger(__name__)
                logger.error(f"Error processing client image: {e}")

    def stars_display(self):
        return '★' * self.rating + '☆' * (5 - self.rating)
    stars_display.short_description = 'Rating'

    def image_preview(self):
        if self.client_picture:
            return format_html('<img src="{}" width="50" height="50" style="border-radius: 50%; object-fit: cover;" />', self.client_picture.url)
        return "No Image"
    image_preview.short_description = 'Profile Picture'

    def __str__(self):
        return f"Review by {self.client_name} ({self.rating} stars)"

# CONTACT FORM SUBMISSION MODEL FOR ADMIN PANEL VIEWING
class ContactInquiry(models.Model):
    id = models.BigAutoField(primary_key=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(
        max_length=20,
        blank=True,
        null=True,
        validators=[RegexValidator(r'^\+?1?\d{9,15}$', 'Enter a valid phone number.')]
    )
    company = models.CharField(max_length=200, blank=True, null=True)
    subject = models.CharField(max_length=200)
    message = models.TextField()

    # Additional fields
    newsletter_subscribed = models.BooleanField(default=False)
    ip_address = models.GenericIPAddressField(blank=True, null=True)
    user_agent = models.TextField(blank=True, null=True)
    referrer = models.URLField(blank=True, null=True)

    # Status tracking
    STATUS_CHOICES = [
        ('new', 'New'),
        ('in_progress', 'In Progress'),
        ('responded', 'Responded'),
        ('closed', 'Closed'),
        ('spam', 'Spam'),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    priority = models.PositiveSmallIntegerField(default=1, choices=[(1, 'Low'), (2, 'Medium'), (3, 'High'), (4, 'Urgent')])

    assigned_to = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='contact_assignments'
    )

    # Response tracking
    response_notes = models.TextField(blank=True, null=True)
    responded_at = models.DateTimeField(blank=True, null=True)
    responded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='contact_responses'
    )

    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Contact Inquiry"
        verbose_name_plural = "Contact Inquiries"
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['-created_at']),
            models.Index(fields=['status', '-created_at']),
        ]

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.subject}"

    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    def get_ip_location_info(self):
        """Get location info from IP (this would require an external service in production)"""
        if not self.ip_address:
            return "Unknown"

        try:
            # In production, you might want to use a service like ipinfo.io or maxmind
            ip_obj = ipaddress.ip_address(self.ip_address)
            return str(ip_obj)
        except ValueError:
            return "Invalid IP"


# DEMO -----------------------------------------------------
class DemoBooking(models.Model):
    SERVICE_CHOICES = [
        ('automation', 'Process Automation'),
        ('ai', 'AI Solutions'),
        ('development', 'Custom Development'),
        ('data', 'Data Intelligence'),
        ('security', 'Security Solutions'),
        ('training', 'Technology Training'),
        ('consulting', 'Consulting'),
        ('other', 'Other'),
    ]

    TIME_SLOTS = [
        ('09:00', '9:00 AM'),
        ('09:30', '9:30 AM'),
        ('10:00', '10:00 AM'),
        ('10:30', '10:30 AM'),
        ('11:00', '11:00 AM'),
        ('11:30', '11:30 AM'),
        ('12:00', '12:00 PM'),
        ('13:00', '1:00 PM'),
        ('13:30', '1:30 PM'),
        ('14:00', '2:00 PM'),
        ('14:30', '2:30 PM'),
        ('15:00', '3:00 PM'),
        ('15:30', '3:30 PM'),
        ('16:00', '4:00 PM'),
        ('16:30', '4:30 PM'),
        ('17:00', '5:00 PM'),
    ]

    # Unique identifier
    booking_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True, primary_key=True)

    # Contact Information
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True, null=True)
    company = models.CharField(max_length=200)
    job_title = models.CharField(max_length=100)

    # Demo Details
    demo_date = models.DateField()
    demo_time = models.CharField(max_length=5, choices=TIME_SLOTS)
    demo_title = models.CharField(max_length=200)
    service_type = models.CharField(max_length=20, choices=SERVICE_CHOICES, blank=True, null=True)
    demo_message = models.TextField(blank=True, null=True)

    # Status Tracking
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
        ('no_show', 'No Show'),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    # Additional Fields
    terms_accepted = models.BooleanField(default=False)
    number_of_attendees = models.PositiveIntegerField(default=1, validators=[MinValueValidator(1), MaxValueValidator(50)])
    meeting_platform = models.CharField(max_length=50, default='Zoom', choices=[
        ('zoom', 'Zoom'),
        ('teams', 'Microsoft Teams'),
        ('google', 'Google Meet'),
        ('other', 'Other'),
    ])

    # Technical Information
    ip_address = models.GenericIPAddressField(blank=True, null=True)
    user_agent = models.TextField(blank=True, null=True)
    referrer = models.URLField(blank=True, null=True)

    # Response Tracking
    meeting_link = models.URLField(blank=True, null=True)
    meeting_id = models.CharField(max_length=100, blank=True, null=True)
    meeting_password = models.CharField(max_length=50, blank=True, null=True)
    confirmed_at = models.DateTimeField(blank=True, null=True)
    confirmed_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        blank=True,
        null=True,
        related_name='confirmed_demos'
    )
    notes = models.TextField(blank=True, null=True)

    # Metadata
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Demo Booking"
        verbose_name_plural = "Demo Bookings"
        ordering = ['-demo_date', 'demo_time']
        indexes = [
            models.Index(fields=['demo_date', 'demo_time']),
            models.Index(fields=['email']),
            models.Index(fields=['status']),
        ]

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.demo_title} ({self.get_demo_datetime()})"

    def get_demo_datetime(self):
        """Combine date and time into a datetime object"""
        from datetime import datetime
        return datetime.combine(self.demo_date, datetime.strptime(self.demo_time, '%H:%M').time())

    def is_upcoming(self):
        """Check if demo is in the future"""
        return self.get_demo_datetime() > timezone.now()

    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    def formatted_date(self):
        return self.demo_date.strftime('%B %d, %Y')

    def formatted_time(self):
        return dict(self.TIME_SLOTS).get(self.demo_time, self.demo_time)

    def formatted_datetime(self):
        return f"{self.formatted_date()} at {self.formatted_time()}"


class Solution(models.Model):
    """Model to store technology solutions information."""

    # Icon choices (using FontAwesome classes)
    ICON_CHOICES = [
        ('fa-code', 'Code'),
        ('fa-robot', 'Robot'),
        ('fa-database', 'Database'),
        ('fa-comments', 'Comments'),
        ('fa-shield-alt', 'Shield'),
        ('fa-server', 'Server'),
        ('fa-network-wired', 'Network'),
        ('fa-graduation-cap', 'Graduation Cap'),
        ('fa-video', 'Video / CCTV'),
        ('fa-id-card', 'Access Control'),
        ('fa-palette', 'Design'),
        ('fa-headset', 'IT Support'),
    ]

    # Slug/id for URL identification
    slug = models.SlugField(max_length=50, unique=True, help_text="Used in URLs and for identification", primary_key=True)

    # Basic information
    title = models.CharField(max_length=100)
    short_description = models.TextField(max_length=200)
    detailed_description = models.TextField()

    # Visual elements
    icon_class = models.CharField(max_length=50, choices=ICON_CHOICES)
    z_index = models.IntegerField(default=0, help_text="CSS z-index value for styling")

    # Features
    features = models.TextField(
        help_text="Enter features separated by new lines. Each line will become a list item."
    )

    # Call to action
    cta_text = models.CharField(max_length=50, default="Learn More")
    cta_link = models.CharField(max_length=200, default="#")

    # Meta
    display_order = models.IntegerField(
        default=0,
        help_text="Order in which solutions are displayed (lower numbers first)"
    )
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['display_order', 'title']
        verbose_name = "Technology Solution"
        verbose_name_plural = "Technology Solutions"
        indexes = [
            models.Index(fields=['is_active', 'display_order']),
        ]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('solution_detail', kwargs={'slug': self.slug})

    ICON_EMOJI = {
        'fa-code': '💻', 'fa-robot': '🤖', 'fa-database': '🗄️', 'fa-comments': '💬',
        'fa-shield-alt': '🛡️', 'fa-server': '🖥️', 'fa-network-wired': '🔌',
        'fa-graduation-cap': '🎓', 'fa-video': '🎥', 'fa-id-card': '🪪',
        'fa-palette': '🎨', 'fa-headset': '🎧',
    }

    def icon_emoji(self):
        """The site doesn't load Font Awesome, so cards use an emoji for the icon."""
        return self.ICON_EMOJI.get(self.icon_class, '⚡')

    def get_features_list(self):
        """Convert features text field to list."""
        if self.features:
            return [feature.strip() for feature in self.features.split('\n') if feature.strip()]
        return []

    def save(self, *args, **kwargs):
        # Auto-generate slug from title if not provided
        if not self.slug and self.title:
            from django.utils.text import slugify
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


class Course(models.Model):
    """Model for storing course information."""

    # Category choices
    CATEGORY_CHOICES = [
        ('python', 'Python'),
        ('javascript', 'JavaScript'),
        ('iot', 'IoT'),
        ('ai', 'AI & ML'),
        ('scratch', 'Scratch for Kids'),
        ('web', 'Web Development'),
        ('mobile', 'Mobile Development'),
        ('data', 'Data Science'),
        ('security', 'Security'),
    ]

    # Level choices
    LEVEL_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
        ('all', 'All Levels'),
    ]

    # Badge choices
    BADGE_CHOICES = [
        ('popular', 'Most Popular'),
        ('new', 'New'),
        ('advanced', 'Advanced'),
        ('kids', 'For Kids'),
        ('', 'No Badge'),
    ]

    # Icon choices (FontAwesome classes)
    ICON_CHOICES = [
        ('fab fa-python', 'Python'),
        ('fab fa-js-square', 'JavaScript'),
        ('fas fa-microchip', 'Microchip/IoT'),
        ('fas fa-robot', 'Robot/AI'),
        ('fas fa-server', 'Server'),
        ('fas fa-chart-line', 'Chart/Data'),
        ('fas fa-shield-alt', 'Shield/Security'),
        ('fas fa-gamepad', 'Gamepad/Kids'),
        ('fab fa-node-js', 'Node.js'),
        ('fas fa-laptop-code', 'Laptop Code'),
        ('fas fa-database', 'Database'),
        ('fas fa-cloud', 'Cloud'),
    ]

    # Basic Information
    id = models.BigAutoField(primary_key=True)  # Keep ID as primary key
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    level = models.CharField(max_length=50, choices=LEVEL_CHOICES)
    badge = models.CharField(max_length=50, choices=BADGE_CHOICES, blank=True)
    icon_class = models.CharField(max_length=50, choices=ICON_CHOICES)
    color = models.CharField(max_length=7, default='#3776AB', help_text="Hex color code")

    # Description
    short_description = models.CharField(max_length=200)
    detailed_description = models.TextField()

    # Course Details
    duration = models.CharField(max_length=50, help_text="e.g., 12 Weeks")
    lessons = models.CharField(max_length=50, help_text="e.g., 48 Lessons")
    students_enrolled = models.IntegerField(default=0)
    rating = models.DecimalField(max_digits=3, decimal_places=1, default=4.5,
                                validators=[MinValueValidator(0), MaxValueValidator(5)])

    # Pricing
    price = models.DecimalField(max_digits=10, decimal_places=2)
    original_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    # Instructor Information
    instructor_name = models.CharField(max_length=100)
    instructor_bio = models.TextField()
    instructor_title = models.CharField(max_length=100, blank=True,
                                        help_text="e.g., Senior AI Engineer")

    # Course Details (JSON-like structure stored as text)
    details = models.JSONField(default=dict, blank=True,
                              help_text="JSON format: {'Mode': 'Online', 'Schedule': 'Mon & Wed'}")

    # Curriculum (stored as JSON for flexibility)
    curriculum = models.JSONField(default=list, blank=True,
                                 help_text="JSON array of modules with lessons")

    # Status
    is_active = models.BooleanField(default=True)
    is_featured = models.BooleanField(default=False)
    display_order = models.IntegerField(default=0)

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['display_order', '-created_at']
        verbose_name = "Course"
        verbose_name_plural = "Courses"

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            from django.utils.text import slugify
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('course_detail', kwargs={'slug': self.slug})

    def discount_percentage(self):
        if self.original_price and self.original_price > self.price:
            return int(((self.original_price - self.price) / self.original_price) * 100)
        return 0

    def formatted_price(self):
        return f"${self.price:.2f}"

    def formatted_original_price(self):
        if self.original_price:
            return f"${self.original_price:.2f}"
        return ""

    def get_details_dict(self):
        """Convert details JSON to dictionary."""
        return self.details if isinstance(self.details, dict) else {}

    def get_curriculum_list(self):
        """Convert curriculum JSON to list."""
        return self.curriculum if isinstance(self.curriculum, list) else []

    def to_dict(self):
        """Convert course to dictionary for JSON serialization"""
        return {
            'id': self.id,
            'title': self.title,
            'category': self.category,
            'level': self.level,
            'badge': self.badge,
            'icon': self.icon_class,
            'description': self.short_description,
            'duration': self.duration,
            'lessons': self.lessons,
            'students': str(self.students_enrolled),
            'rating': str(self.rating),
            'instructor': self.instructor_name,
            'price': float(self.price) if self.price else 0.0,
            'originalPrice': float(self.original_price) if self.original_price else None,
            'color': self.color,
            'details': self.get_details_dict() or {},
            'curriculum': self.get_curriculum_list() or [],
        }


class CourseEnrollment(models.Model):
    """Model for student course enrollments."""

    # Enrollment Status
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    # Payment Status
    PAYMENT_CHOICES = [
        ('pending', 'Pending Payment'),
        ('paid', 'Paid'),
        ('failed', 'Payment Failed'),
        ('refunded', 'Refunded'),
    ]

    # Experience Level
    EXPERIENCE_CHOICES = [
        ('beginner', 'Beginner (0-1 years)'),
        ('intermediate', 'Intermediate (1-3 years)'),
        ('advanced', 'Advanced (3+ years)'),
    ]

    # Student Information
    id = models.BigAutoField(primary_key=True)
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)

    # Course Information
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')

    # Additional Information
    country = models.CharField(max_length=100)
    experience_level = models.CharField(max_length=50, choices=EXPERIENCE_CHOICES)
    learning_goals = models.TextField(blank=True)

    # Enrollment Details
    enrollment_date = models.DateTimeField(auto_now_add=True)
    start_date = models.DateField(null=True, blank=True)
    completion_date = models.DateField(null=True, blank=True)

    # Status
    status = models.CharField(max_length=50, choices=STATUS_CHOICES, default='pending')
    payment_status = models.CharField(max_length=50, choices=PAYMENT_CHOICES, default='pending')
    payment_id = models.CharField(max_length=100, blank=True)

    # Payment Details
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    platform_fee = models.DecimalField(max_digits=10, decimal_places=2, default=10.00)
    tax_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    # Additional Fields
    notes = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-enrollment_date']
        unique_together = ['email', 'course']
        verbose_name = "Course Enrollment"
        verbose_name_plural = "Course Enrollments"

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.course.title}"

    def full_name(self):
        return f"{self.first_name} {self.last_name}"

    def calculate_total_amount(self):
        """Calculate total amount including fees and tax."""
        base_amount = Decimal(str(self.course.price))
        platform_fee = Decimal(str(self.platform_fee))
        tax_rate = Decimal('0.10')  # 10% tax
        tax_amount = (base_amount + platform_fee) * tax_rate
        return base_amount + platform_fee + tax_amount

    def save(self, *args, **kwargs):
        # Auto-calculate total amount if not set
        if not self.total_amount:
            self.total_amount = self.calculate_total_amount()
            self.tax_amount = (Decimal(str(self.course.price)) + Decimal(str(self.platform_fee))) * Decimal('0.10')

        # Auto-set amount_paid if payment is marked as paid
        if self.payment_status == 'paid' and self.amount_paid == 0:
            self.amount_paid = self.total_amount

        super().save(*args, **kwargs)


class PricingPlan(models.Model):
    """A plan shown on the /pricing page. Fully admin-editable so the page
    never needs a code change to update copy, price or features."""

    name = models.CharField(max_length=60, help_text="e.g. Starter, Premium, Enterprise")
    slug = models.SlugField(max_length=70, unique=True, blank=True)
    tagline = models.CharField(max_length=200, help_text="One line describing who this plan is for")

    project_price = models.DecimalField(
        max_digits=12, decimal_places=2, null=True, blank=True,
        help_text="One-time project price ('starting from'). Leave blank for a 'Let's Talk' / custom-quote plan"
    )
    maintenance_monthly = models.DecimalField(
        max_digits=10, decimal_places=2, null=True, blank=True,
        help_text="Optional monthly maintenance / care plan price. Blank hides the maintenance line."
    )
    maintenance_note = models.CharField(
        max_length=200, blank=True, default="",
        help_text="What the monthly maintenance covers, e.g. 'Hosting, backups, security updates, 2 hrs of changes'"
    )
    delivery_time = models.CharField(
        max_length=60, blank=True, default="",
        help_text="Typical delivery time, e.g. '2-3 weeks'"
    )
    currency_symbol = models.CharField(max_length=4, default="KES")
    custom_price_label = models.CharField(
        max_length=40, blank=True, default="",
        help_text="Shown instead of a number, e.g. \"Let's Talk\" (for the Enterprise/custom plan)"
    )

    is_featured = models.BooleanField(default=False, help_text="Highlights this plan as 'Most Popular'")
    featured_badge_text = models.CharField(max_length=40, default="Most Popular")
    eyebrow_text = models.CharField(
        max_length=40, blank=True, default="",
        help_text="Small label above the plan name, e.g. 'Enterprise'"
    )

    cta_text = models.CharField(max_length=60, default="Get Started")
    cta_url_name = models.CharField(
        max_length=100, blank=True, default="contact",
        help_text="A named URL to reverse (e.g. 'contact'). Falls back to cta_external_url if it can't be resolved."
    )
    cta_external_url = models.CharField(max_length=300, blank=True, default="")

    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "id"]
        verbose_name = "Pricing Plan"
        verbose_name_plural = "Pricing Plans"
        indexes = [
            models.Index(fields=['is_active', 'display_order']),
        ]

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_cta_url(self):
        if self.cta_url_name:
            try:
                return reverse(self.cta_url_name)
            except Exception:
                pass
        return self.cta_external_url or "#"


class PricingFeature(models.Model):
    plan = models.ForeignKey(PricingPlan, on_delete=models.CASCADE, related_name="features")
    text = models.CharField(max_length=200)
    is_included = models.BooleanField(default=True, help_text="Unchecked shows a dimmed ✗ row")
    display_order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["display_order", "id"]
        verbose_name = "Pricing Feature"
        verbose_name_plural = "Pricing Features"

    def __str__(self):
        return f"{self.plan.name}: {self.text}"


class PricingFAQ(models.Model):
    question = models.CharField(max_length=200)
    answer = models.TextField()
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["display_order", "id"]
        verbose_name = "Pricing FAQ"
        verbose_name_plural = "Pricing FAQs"

    def __str__(self):
        return self.question


class PortfolioProject(models.Model):
    """A case study / completed project shown on the /portfolio page."""

    CATEGORY_CHOICES = [
        ("web", "Web Development"),
        ("mobile", "Mobile App"),
        ("api", "API / Backend"),
        ("ai", "AI & Automation"),
        ("ecommerce", "E-Commerce"),
        ("branding", "Branding & Design"),
        ("other", "Other"),
    ]

    title = models.CharField(max_length=150)
    slug = models.SlugField(max_length=170, unique=True, blank=True)
    client_name = models.CharField(max_length=150, blank=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default="web")
    summary = models.CharField(max_length=280, help_text="Short summary shown on the grid card")
    description = models.TextField(blank=True, help_text="Longer case-study copy")
    technologies = models.CharField(
        max_length=300, blank=True,
        help_text="Comma-separated, e.g. Django, React Native, PostgreSQL"
    )

    cover_image = models.ImageField(upload_to="portfolio/", blank=True, null=True, validators=[validate_image_10mb])
    cover_image_url = models.URLField(blank=True, help_text="Optional fallback image if no file is uploaded")

    project_url = models.URLField(blank=True, help_text="Live site / app store link")
    completed_year = models.PositiveIntegerField(blank=True, null=True)

    is_featured = models.BooleanField(default=False)
    display_order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "-completed_year", "-created_at"]
        verbose_name = "Portfolio Project"
        verbose_name_plural = "Portfolio Projects"
        indexes = [
            models.Index(fields=['is_active', 'category']),
            models.Index(fields=['is_active', 'is_featured']),
        ]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.title)[:160] or "project"
            slug, i = base, 2
            while PortfolioProject.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base}-{i}"
                i += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("portfolio_detail", kwargs={"slug": self.slug})

    def cover(self):
        if self.cover_image:
            return self.cover_image.url
        return self.cover_image_url or "https://images.unsplash.com/photo-1518770660439-4636190af475?w=1200&q=80"

    def tech_list(self):
        return [t.strip() for t in self.technologies.split(",") if t.strip()]


class CourseStat(models.Model):
    """Model for storing course statistics."""
    id = models.BigAutoField(primary_key=True)
    total_courses = models.IntegerField(default=0)
    total_students = models.IntegerField(default=0)
    satisfaction_rate = models.DecimalField(max_digits=4, decimal_places=1, default=98.0)
    total_instructors = models.IntegerField(default=0)
    last_updated = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Course Statistic"
        verbose_name_plural = "Course Statistics"

    def __str__(self):
        return f"Course Statistics ({self.last_updated.date()})"


class FunnelLead(models.Model):
    """A visitor who answered the first-visit pop-up (industry -> need -> details)."""

    STATUS_CHOICES = [("new", "New"), ("contacted", "Contacted"), ("won", "Won"), ("lost", "Lost")]

    niche = models.CharField(max_length=30, db_index=True)
    service = models.CharField(max_length=30, blank=True)
    name = models.CharField(max_length=120)
    company = models.CharField(max_length=160, blank=True)
    goal = models.TextField("What they want to build", blank=True, max_length=1500)
    phone = models.CharField(max_length=40, blank=True)
    status = models.CharField(max_length=12, choices=STATUS_CHOICES, default="new")
    page = models.CharField(max_length=300, blank=True, help_text="Page the pop-up was shown on")
    referrer = models.CharField(max_length=300, blank=True)
    ip_address = models.GenericIPAddressField(blank=True, null=True)
    user_agent = models.CharField(max_length=300, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Pop-up lead"
        verbose_name_plural = "Pop-up leads"

    def __str__(self):
        return f"{self.name} ({self.niche})"

    def niche_name(self):
        from .niches import NICHE_BY_SLUG
        return NICHE_BY_SLUG.get(self.niche, {}).get("name", self.niche)

    def service_name(self):
        from .niches import SERVICE_BY_SLUG
        return SERVICE_BY_SLUG.get(self.service, {}).get("name", self.service or "Not sure yet")


class SiteSettings(models.Model):
    """One editable record (admin → Site settings) for contact details, location, hours and socials.

    Read everywhere through the `SITE` template variable (Home/context_processors.py). Cached; saving clears
    the cache (including cached pages), so changes show on the next page load.
    """
    CACHE_KEY = "site_settings_v1"

    # Contact
    email = models.EmailField("Main email", default="info@blackcodelab.com")
    sales_email = models.EmailField("Sales email", blank=True, help_text="Optional. Shown on the contact page if set.")
    phone = models.CharField("Call number", max_length=20, default="+254181405430",
                             help_text="International format, e.g. +254712345678. Used for every “Call us” button.")
    whatsapp = models.CharField("WhatsApp number", max_length=20, default="254799804185",
                                help_text="Digits only with country code, no + (e.g. 254712345678). Used for every WhatsApp button.")
    whatsapp_message = models.CharField("Default WhatsApp message", max_length=200,
                                        default="Hi BlackCodeLabs, I'd like to talk about a project")

    # The /socials/ page and its "Save my contact" card
    contact_name = models.CharField("Your name", max_length=80, default="Odhiambo Churchill")
    contact_title = models.CharField("Your title", max_length=60, default="CEO")
    info_email = models.EmailField("Info email", blank=True, default="info@blackcodelab.com")
    projects_delivered = models.PositiveIntegerField("Projects delivered", default=100,
                                                     help_text="Shown with a “+”, e.g. 100+.")

    # Location
    location = models.CharField("Location (short)", max_length=120, default="Nairobi, Kenya",
                                help_text="Shown in the footer and contact page.")
    street_address = models.CharField(max_length=200, blank=True, help_text="Optional, e.g. building, road and floor.")
    city = models.CharField(max_length=80, default="Nairobi")
    country_code = models.CharField(max_length=2, default="KE")
    map_url = models.URLField("Google Maps link", blank=True)
    remote_note = models.CharField("Location note", max_length=120, default="Based in Nairobi · Serving East Africa and clients worldwide",
                                   blank=True)

    # Hours
    hours_weekdays = models.CharField("Mon – Fri", max_length=60, default="Open 24 hours")
    hours_saturday = models.CharField("Saturday", max_length=60, default="Open 24 hours")
    hours_sunday = models.CharField("Sunday", max_length=60, default="Open 24 hours")
    hours_timezone = models.CharField("Time zone label", max_length=40, default="EAT / UTC+3")
    response_time = models.CharField(max_length=60, default="4–8 hours", help_text="“Typically respond within …”")

    # Brand
    footer_text = models.CharField(max_length=300, default="Elite software engineering for the digital age. "
                                   "We build systems that power tomorrow's most ambitious businesses.")

    # Socials (leave blank to hide)
    x_twitter = models.URLField("X (Twitter)", blank=True, default="https://twitter.com/blackcodelabs")
    linkedin = models.URLField("LinkedIn", blank=True, default="https://www.linkedin.com/company/blackcodelabs/")
    github = models.URLField("GitHub", blank=True, default="https://github.com/ceoblackcodelabs")
    instagram = models.URLField(blank=True)
    youtube = models.URLField("YouTube", blank=True)
    facebook = models.URLField(blank=True)
    tiktok = models.URLField("TikTok", blank=True)
    google_reviews = models.URLField("Google reviews link", blank=True)
    google_rating = models.DecimalField("Google rating", max_digits=2, decimal_places=1, null=True, blank=True,
                                        help_text="e.g. 4.9. Shown on the home page until live reviews are connected.")
    google_review_count = models.PositiveIntegerField("Google review count", null=True, blank=True,
                                                      help_text="e.g. 14. Replaced automatically once the Google API key is set.")
    profile_links = models.TextField(
        "Other profile links", blank=True,
        help_text="One web address per line: Google Business Profile, Bing Places, Apple Business Connect, Clutch, "
                  "GoodFirms, LinkedIn company page. Shared with Google and AI search as proof these profiles are yours.")

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = verbose_name_plural = "Site settings"

    def __str__(self):
        return "Site settings"

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)
        from django.core.cache import cache
        # Pages are cached for a few minutes; clear everything so the change is visible right away.
        # (Only page/content caches live there; sessions are stored in the database.)
        cache.clear()

    def delete(self, *args, **kwargs):
        pass  # the single record stays

    @classmethod
    def load(cls):
        from django.core.cache import cache
        obj = cache.get(cls.CACHE_KEY)
        if obj is None:
            obj, _ = cls.objects.get_or_create(pk=1)
            cache.set(cls.CACHE_KEY, obj, 3600)
        return obj

    # Display helpers -------------------------------------------------------
    @property
    def phone_display(self):
        return _pretty_phone(self.phone)

    @property
    def phone_tel(self):
        return "+" + "".join(c for c in self.phone if c.isdigit())

    @property
    def whatsapp_digits(self):
        return "".join(c for c in self.whatsapp if c.isdigit())

    @property
    def whatsapp_display(self):
        return _pretty_phone(self.whatsapp_digits)

    @property
    def same_as(self):
        """Every profile URL that proves who we are (socials plus the directory listings), de-duplicated."""
        urls = [u for _, u in self.socials]
        urls += [l.strip() for l in (self.profile_links or "").splitlines() if l.strip().startswith("http")]
        return list(dict.fromkeys(urls))

    @property
    def socials(self):
        """[(name, url)] for every filled-in profile, in display order."""
        pairs = [("X (Twitter)", self.x_twitter), ("LinkedIn", self.linkedin), ("GitHub", self.github),
                 ("Instagram", self.instagram), ("YouTube", self.youtube), ("Facebook", self.facebook),
                 ("TikTok", self.tiktok)]
        return [(n, u) for n, u in pairs if u]


def _pretty_phone(raw):
    """'254712345678' / '+254712345678' -> '+254 712 345 678'; anything else is returned as typed."""
    d = "".join(c for c in raw if c.isdigit())
    if len(d) == 12 and d.startswith("254"):
        return f"+254 {d[3:6]} {d[6:9]} {d[9:]}"
    return raw
