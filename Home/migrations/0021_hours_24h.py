from django.db import migrations, models


def set_hours(apps, schema_editor):
    S = apps.get_model("Home", "SiteSettings")
    for s in S.objects.all():
        s.hours_weekdays = s.hours_saturday = s.hours_sunday = "Open 24 hours"
        s.save()


class Migration(migrations.Migration):
    dependencies = [("Home", "0020_google_rating")]
    operations = [
        migrations.AlterField("sitesettings", "hours_weekdays", models.CharField("Mon – Fri", max_length=60, default="Open 24 hours")),
        migrations.AlterField("sitesettings", "hours_saturday", models.CharField("Saturday", max_length=60, default="Open 24 hours")),
        migrations.AlterField("sitesettings", "hours_sunday", models.CharField("Sunday", max_length=60, default="Open 24 hours")),
        migrations.RunPython(set_hours, migrations.RunPython.noop),
    ]


def fix_profile_url(apps, schema_editor):
    S = apps.get_model("Home", "SiteSettings")
    good = "https://g.page/r/CVeAWbmwdPZoEBI"
    for s in S.objects.all():
        if "maps?cid=7563360926588043351" in (s.map_url or ""):
            s.map_url = good
        s.profile_links = "\n".join(l for l in (s.profile_links or "").splitlines() if "cid=7563360926588043351" not in l)
        s.save()


Migration.operations.append(migrations.RunPython(fix_profile_url, migrations.RunPython.noop))
