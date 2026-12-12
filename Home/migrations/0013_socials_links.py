from django.db import migrations

# Carry over the profile links the /socials/ page used to have hard-coded, so they can now be edited in the admin.
# Only empty boxes and the never-real default company links are filled.
LINKS = {
    "instagram": ("", "https://instagram.com/b74ck5h33p"),
    "tiktok": ("", "https://tiktok.com/@blackcodelab5"),
    "youtube": ("", "https://youtube.com/@Blackcodelab5"),
    "facebook": ("", "https://facebook.com/b74ck5h33p"),
    "google_reviews": ("", "https://g.page/r/CVeAWbmwdPZoEBI/review"),
    "linkedin": ("https://linkedin.com/company/blackcodelabs", "https://linkedin.com/in/odhiambo-churchill"),
    "github": ("https://github.com/blackcodelabs", "https://github.com/ceoblackcodelabs"),
}


def fill(apps, schema_editor):
    SiteSettings = apps.get_model("Home", "SiteSettings")
    obj, _ = SiteSettings.objects.get_or_create(pk=1)
    for field, (placeholder, url) in LINKS.items():
        if getattr(obj, field) in ("", placeholder):
            setattr(obj, field, url)
    obj.save()


class Migration(migrations.Migration):
    dependencies = [("Home", "0012_socials_page_contact")]
    operations = [migrations.RunPython(fill, migrations.RunPython.noop)]
