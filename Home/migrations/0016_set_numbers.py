from django.db import migrations

# The business numbers from 2026-12-12: one for calls, one for WhatsApp.


def set_numbers(apps, schema_editor):
    SiteSettings = apps.get_model("Home", "SiteSettings")
    SiteSettings.objects.update_or_create(pk=1, defaults={"phone": "+254181405430", "whatsapp": "254799804185"})


class Migration(migrations.Migration):
    dependencies = [("Home", "0015_new_numbers")]
    operations = [migrations.RunPython(set_numbers, migrations.RunPython.noop)]
