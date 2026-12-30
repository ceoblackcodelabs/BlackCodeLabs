from django.db import migrations, models

URL = "https://www.linkedin.com/company/blackcodelabs/"


def fix(apps, schema_editor):
    S = apps.get_model("Home", "SiteSettings")
    for s in S.objects.all():
        s.linkedin = URL
        s.profile_links = "\n".join(l for l in (s.profile_links or "").splitlines() if l.strip() and l.strip() != URL)
        s.save()


class Migration(migrations.Migration):
    dependencies = [("Home", "0024_linkedin_company_page")]
    operations = [
        migrations.AlterField("sitesettings", "linkedin", models.URLField("LinkedIn", blank=True, default=URL)),
        migrations.RunPython(fix, migrations.RunPython.noop),
    ]
